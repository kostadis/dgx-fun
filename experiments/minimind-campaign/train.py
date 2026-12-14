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
OUT = ROOT / 'run'
OUT.mkdir(exist_ok=False)
records = [json.loads(line) for line in (ROOT / 'corpus.jsonl').read_text().splitlines()]
tok = Tokenizer(models.BPE(unk_token='<unk>'))
tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
tok.decoder = decoders.ByteLevel()
tok.train_from_iterator((r['text'] for r in records if r['split']=='train'),
    trainers.BpeTrainer(vocab_size=8000, special_tokens=['<unk>','<bos>','<eos>'],
                        initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
tok.save(str(OUT / 'tokenizer.json'))
data = {}
for split in ('train','validation'):
    ids=[]
    for r in records:
        if r['split'] == split:
            ids.extend([1] + tok.encode(r['text']).ids + [2])
    data[split] = torch.tensor(ids, dtype=torch.long)
    torch.save(data[split], OUT / f'{split}-tokens.pt')

cfg=MiniMindConfig(vocab_size=tok.get_vocab_size(), hidden_size=768,
                   num_hidden_layers=8, max_position_embeddings=512)
model=MiniMindForCausalLM(cfg).cuda()
optimizer=torch.optim.AdamW(model.parameters(),lr=3e-4,weight_decay=0.1)
seq=512
batch=8
epochs=2
blocks=data['train'].numel()//seq
steps_per_epoch=math.ceil(blocks/batch)
total_steps=epochs*steps_per_epoch
meta=dict(seed=604, config=cfg.to_dict(), parameters=sum(p.numel() for p in model.parameters()),
          tokens={k:v.numel() for k,v in data.items()}, epochs=epochs, batch_size=batch,
          seq_len=seq, total_steps=total_steps, wall_limit_seconds=5400,
          torch=torch.__version__, gpu=torch.cuda.get_device_name(),
          corpus_sha256=hashlib.sha256((ROOT/'corpus.jsonl').read_bytes()).hexdigest(),
          pretrained_weights=False, tokenizer='BPE trained on training split only')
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
    for prompt in prompts:
        x=torch.tensor([tok.encode(prompt).ids],device='cuda')
        with torch.autocast('cuda',dtype=torch.bfloat16):
            for _ in range(80):
                logits=model(x[:,-seq:],logits_to_keep=1).logits[:,-1,:]
                nxt=logits.argmax(-1,keepdim=True)
                x=torch.cat((x,nxt),dim=1)
                if nxt.item()==2: break
        samples.append(dict(prompt=prompt,completion=tok.decode(x[0].tolist())))
    result=dict(step=step,loss=scores,samples=samples,elapsed_seconds=time.monotonic()-started)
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
        order=torch.randperm(blocks,generator=torch.Generator().manual_seed(604+epoch))
        for start in range(0,blocks,batch):
            step+=1
            lr=3e-4*min(1.,step/50)*(.1+.9*(1+math.cos(math.pi*step/total_steps))/2)
            for group in optimizer.param_groups: group['lr']=lr
            x=batch_at('train',order[start:start+batch])
            optimizer.zero_grad(set_to_none=True)
            with torch.autocast('cuda',dtype=torch.bfloat16): loss=model(x,labels=x).loss
            assert torch.isfinite(loss), 'Nonfinite loss'
            loss.backward()
            norm=torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
            assert torch.isfinite(norm), 'Nonfinite gradient'
            optimizer.step()
            row=dict(step=step,epoch=epoch+1,loss=float(loss),lr=lr,
                     elapsed_seconds=time.monotonic()-started,
                     peak_gpu_bytes=torch.cuda.max_memory_allocated())
            log.write(json.dumps(row)+'\n')
            if step%10==0: print(json.dumps(row),flush=True)
            if step%250==0: evaluate(step)
            if time.monotonic()-started>5400:
                reason='wall_limit';break
        if reason=='wall_limit':break
if step%250: evaluate(step)
(OUT/'complete.json').write_text(json.dumps(dict(step=step,reason=reason,elapsed_seconds=time.monotonic()-started)))
print('COMPLETE',flush=True)
