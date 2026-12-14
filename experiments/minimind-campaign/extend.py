"""Exploratory MiniMind pretraining; no pretrained weights or external telemetry."""
import hashlib
import json
import math
import os
import random
import sys
import time
from pathlib import Path

os.environ['TOKENIZERS_PARALLELISM'] = 'false'
import torch
from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders

ROOT = Path('/work')
sys.path.insert(0, str(ROOT / 'upstream'))
from model.model_minimind import MiniMindConfig, MiniMindForCausalLM

torch.set_num_threads(8)
torch.manual_seed(604)
random.seed(604)
BASE = ROOT / 'run'
OUT = ROOT / os.environ.get('MINIMIND_OUTPUT', 'run-extended')
OUT.mkdir(exist_ok=False)
tok = Tokenizer.from_file(str(BASE / 'tokenizer.json'))
data = {split: torch.load(BASE / f'{split}-tokens.pt', weights_only=True)
        for split in ('train', 'validation')}
cfg=MiniMindConfig(vocab_size=tok.get_vocab_size(), hidden_size=768,
                   num_hidden_layers=8, max_position_embeddings=512)
model=MiniMindForCausalLM(cfg).cuda()
optimizer=torch.optim.AdamW(model.parameters(),lr=1e-4,weight_decay=0.1)
checkpoint=BASE / 'checkpoint-002122.pt'
saved=torch.load(checkpoint, map_location='cpu', weights_only=True)
model.load_state_dict(saved['model'])
optimizer.load_state_dict(saved['optimizer'])
torch.set_rng_state(saved['torch_rng'])
torch.cuda.set_rng_state(saved['cuda_rng'])
assert saved['step']==2122
parent_sha=hashlib.sha256(checkpoint.read_bytes()).hexdigest()
del saved

seq=512
batch=8
epochs=4
blocks=data['train'].numel()//seq
steps_per_epoch=math.ceil(blocks/batch)
total_steps=epochs*steps_per_epoch
meta=dict(seed=604, config=cfg.to_dict(), parameters=sum(p.numel() for p in model.parameters()),
          tokens={k:v.numel() for k,v in data.items()}, epochs=epochs, batch_size=batch,
          seq_len=seq, total_steps=total_steps, wall_limit_seconds=5400,
          torch=torch.__version__, gpu=torch.cuda.get_device_name(),
          corpus_sha256=hashlib.sha256((ROOT/'corpus.jsonl').read_bytes()).hexdigest(),
          pretrained_weights=False, tokenizer='Unchanged v1 tokenizer',
          parent_checkpoint_sha256=parent_sha, parent_steps=2122, parent_epochs=2,
          learning_rate='New 4-epoch cosine schedule, peak 1e-4, floor 1e-5, 50-step warmup',
          sampling={'temperature':0.8,'top_k':40,'seed_per_prompt':1604})
(OUT/'metadata.json').write_text(json.dumps(meta,indent=2))
print(json.dumps(meta),flush=True)
prompts=['Campaign: Phandalin\n\nThe party arrived at',
         'Iymrith was', 'Falcon the Hunter said, "',
         'Campaign: out-of-the-abyss\n\nThe drow',
         'The party decided to', 'Campaign: Hillsfar\n\nThe city of Hillsfar']
def batch_at(split, indices):
    return torch.stack([data[split][int(i)*seq:(int(i)+1)*seq] for i in indices]).cuda()

@torch.inference_mode()
def evaluate(step):
    model.eval()
    scores={}
    for split in data:
        n=data[split].numel()//seq
        indices=torch.randperm(n,generator=torch.Generator().manual_seed(901))[:64]
        losses=[]
        for start in range(0,len(indices),batch):
            x=batch_at(split,indices[start:start+batch])
            with torch.autocast('cuda',dtype=torch.bfloat16):
                loss=model(x,labels=x).loss
            losses.append(float(loss))
        scores[split]=sum(losses)/len(losses)
    samples=[]
    for mode in ('greedy','sampled'):
        for prompt_index,prompt in enumerate(prompts):
            generator=torch.Generator(device='cuda').manual_seed(1604+prompt_index)
            x=torch.tensor([tok.encode(prompt).ids],device='cuda')
            with torch.autocast('cuda',dtype=torch.bfloat16):
                for _ in range(80):
                    logits=model(x[:,-seq:],logits_to_keep=1).logits[:,-1,:].float()
                    if mode=='greedy':
                        nxt=logits.argmax(-1,keepdim=True)
                    else:
                        values,indices=torch.topk(logits/0.8,k=40,dim=-1)
                        choice=torch.multinomial(values.softmax(-1),1,generator=generator)
                        nxt=indices.gather(-1,choice)
                    x=torch.cat((x,nxt),dim=1)
                    if nxt.item()==2: break
            samples.append(dict(prompt=prompt,mode=mode,completion=tok.decode(x[0].tolist())))
    result=dict(step=step,total_step=2122+step,total_epochs=2+step/steps_per_epoch,loss=scores,samples=samples,elapsed_seconds=time.monotonic()-started)
    (OUT/f'eval-{step:06d}.json').write_text(json.dumps(result,indent=2))
    torch.save(dict(model=model.state_dict(),optimizer=optimizer.state_dict(),step=step,
                    torch_rng=torch.get_rng_state(),cuda_rng=torch.cuda.get_rng_state()),
               OUT/f'checkpoint-{step:06d}.pt')
    print(json.dumps({'evaluation':step,'loss':scores,'elapsed':result['elapsed_seconds']}),flush=True)
    model.train()

started=time.monotonic()
evaluate(0)
step=0
reason='epochs_complete'
with (OUT/'metrics.jsonl').open('w',buffering=1) as log:
    for epoch in range(epochs):
        order=torch.randperm(blocks,generator=torch.Generator().manual_seed(606+epoch))
        for start in range(0,blocks,batch):
            step+=1
            lr=1e-4*min(1.,step/50)*(.1+.9*(1+math.cos(math.pi*step/total_steps))/2)
            for group in optimizer.param_groups: group['lr']=lr
            x=batch_at('train',order[start:start+batch])
            optimizer.zero_grad(set_to_none=True)
            with torch.autocast('cuda',dtype=torch.bfloat16): loss=model(x,labels=x).loss
            assert torch.isfinite(loss), 'Nonfinite loss'
            loss.backward()
            norm=torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
            assert torch.isfinite(norm), 'Nonfinite gradient'
            optimizer.step()
            row=dict(step=step,epoch=epoch+3,loss=float(loss),lr=lr,
                     elapsed_seconds=time.monotonic()-started,
                     peak_gpu_bytes=torch.cuda.max_memory_allocated())
            log.write(json.dumps(row)+'\n')
            if step%10==0: print(json.dumps(row),flush=True)
            if step%steps_per_epoch==0: evaluate(step)
            if time.monotonic()-started>5400:
                reason='wall_limit';break
        if reason=='wall_limit':break
if step%steps_per_epoch: evaluate(step)
(OUT/'complete.json').write_text(json.dumps(dict(step=step,reason=reason,elapsed_seconds=time.monotonic()-started)))
print('COMPLETE',flush=True)
