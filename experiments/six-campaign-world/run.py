"""Sequential full-parameter CPT/SFT comparison on an immutable local snapshot."""
import os,time,json,math,hashlib,random,argparse,sys
from pathlib import Path
os.environ['TOKENIZERS_PARALLELISM']='false'
import torch
from transformers import AutoTokenizer,AutoModelForCausalLM
from checks import assistant_labels,validate,output_keys
ROOT=Path('/work');DATA=ROOT/'data';OUT=ROOT/'results'
OUT.mkdir(exist_ok=True)
torch.set_num_threads(8)
SEED=604;SEQ=512
CONFIG=dict(seed=SEED,sequence_length=SEQ,cpt_epochs=1,cpt_lr=1e-5,cpt_accumulation=2,cpt_microbatch=4,sft_epochs=3,sft_lr=2e-5,sft_accumulation=4,max_new_tokens=120,temperature=0.7,top_p=0.9,top_k=20,wall_limit_seconds_per_arm=10800,model_revision='c1899de289a04d12100db370d81485cdf75e47ca')
tok=AutoTokenizer.from_pretrained(ROOT/'base',local_files_only=True)
CORPUS_ONLY=len(sys.argv)>1 and sys.argv[1] in ['benchmark-corpus','corpus']
evaldata=json.loads((DATA/'eval.json').read_text());train=[] if CORPUS_ONLY else json.loads((DATA/'train.json').read_text());sources=json.loads((DATA/'sources.json').read_text())
validate(train,evaldata,sources)
for name,digest in json.loads((DATA/('corpus-manifest.json' if CORPUS_ONLY else 'input-manifest.json')).read_text()).items():
 assert hashlib.sha256((DATA/name).read_bytes()).hexdigest()==digest, name
assert CORPUS_ONLY or (train and all(any(r['campaign']==c and r['kind']==k for r in train) for c in {r['campaign'] for r in train} for k in ['fact','boundary','roleplay','hypothesis']))
assert CORPUS_ONLY or len({r['campaign'] for r in train})==6
assert hashlib.sha256((DATA/'eval.json').read_bytes()).hexdigest()==json.loads((DATA/'eval-freeze.json').read_text())['sha256']

def write(path,value):path.write_text(json.dumps(value,indent=2,ensure_ascii=False))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def seed():
 random.seed(SEED);torch.manual_seed(SEED);torch.cuda.manual_seed_all(SEED)
def load(parent):
 seed()
 return AutoModelForCausalLM.from_pretrained(parent,local_files_only=True,dtype=torch.float32,attn_implementation='sdpa').cuda()
def messages(row,context):
 if row['kind'] in ('fact','boundary'):
  system='Answer this campaign-world question accurately and briefly. Distinguish played events, reported beliefs, GM secrets and future plans. Respect the stated viewpoint and knowledge boundary. If the answer is unknown, say so. Do not invent facts or references.'
 elif row['kind']=='roleplay':
  system=f"Portray {row['actor']} in the {row['campaign']} campaign. Reply only as this character's spoken dialogue in first person, in 1–3 sentences. This is a hypothetical scene, not historical canon. Respect the stated knowledge boundary and timeline. Do not imitate another character or reveal facts this character does not know. Timeline: {row['timeline']}"
 else:
  system='Act as a GM exploring this campaign world. Propose a concise new possibility with a source-grounded rationale. Explicitly mark it hypothetical, not an event that happened. Respect character motives, uncertainty, chronology and known constraints. Do not invent historical evidence.'
 question=f"Campaign: {row['campaign']}\nQuestion or situation: {row['prompt']}"
 if context:question='Supporting material (may include reports or plans, not all completed history):\n'+row['evidence']+'\n\n'+question
 return [{'role':'system','content':system},{'role':'user','content':question}]
def encode_sft(row,context):
 prefix=tok.apply_chat_template(messages(row,context),tokenize=True,add_generation_prompt=True,enable_thinking=False,return_dict=False)
 if not row['answer'].strip():raise ValueError('Empty assistant answer')
 answer=tok.encode(row['answer'],add_special_tokens=False)+[tok.eos_token_id]
 full=prefix+answer
 labels=assistant_labels(prefix,full)
 # SFT uses variable lengths up to 2048; reject rather than silently drop target.
 if len(full)>2048:raise ValueError(f'SFT example too long: {row["id"]} ({len(full)})')
 assert all(v==-100 for v in labels[:len(prefix)]) and labels[len(prefix):]==answer
 return torch.tensor(full),torch.tensor(labels)

@torch.inference_mode()
def evaluate(model,arm):
 model.eval();dest=OUT/arm;dest.mkdir(exist_ok=True);path=dest/'outputs.jsonl'
 records=[json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
 expected={(r['id'],c) for r in evaldata for c in (False,True)}
 done=output_keys(records,expected)
 if done==expected:
  write(dest/'eval-complete.json',dict(outputs=len(records),errors=sum(r['finish_reason']=='error' for r in records),seconds_this_invocation=0))
  return
 t0=time.monotonic()
 with path.open('a',buffering=1) as f:
  for i,row in enumerate(evaldata):
   for context in (False,True):
    if (row['id'],context) in done:continue
    inp=tok.apply_chat_template(messages(row,context),tokenize=True,add_generation_prompt=True,enable_thinking=False,return_tensors='pt',return_dict=False).cuda()
    torch.manual_seed(SEED+i);torch.cuda.manual_seed_all(SEED+i)
    started=time.monotonic()
    record=dict(arm=arm,id=row['id'],kind=row['kind'],context=context,prompt=row['prompt'],input_tokens=inp.shape[1])
    try:
     with torch.autocast('cuda',dtype=torch.bfloat16):
      output=model.generate(inp,max_new_tokens=CONFIG['max_new_tokens'],do_sample=True,temperature=CONFIG['temperature'],top_p=CONFIG['top_p'],top_k=CONFIG['top_k'],pad_token_id=tok.eos_token_id,eos_token_id=tok.eos_token_id)
     ids=output[0,inp.shape[1]:].tolist();stopped=bool(ids and ids[-1]==tok.eos_token_id)
     record.update(output_tokens=len(ids),finish_reason='stop' if stopped else 'length',seconds=time.monotonic()-started,answer=tok.decode(ids,skip_special_tokens=True))
    except Exception as err:
     record.update(output_tokens=0,finish_reason='error',seconds=time.monotonic()-started,answer='',error=repr(err))
     torch.cuda.empty_cache()
    f.write(json.dumps(record,ensure_ascii=False)+'\n');records.append(record)
   if (i+1)%6==0:print(json.dumps({'evaluation':arm,'cases':i+1,'seconds':time.monotonic()-t0}),flush=True)
 assert output_keys(records,expected)==expected
 write(dest/'eval-complete.json',dict(outputs=len(records),errors=sum(r['finish_reason']=='error' for r in records),seconds_this_invocation=time.monotonic()-t0))

def cpt_blocks():
 p=OUT/'cpt-tokens.pt'
 if p.exists():return torch.load(p,weights_only=True)
 inputs=[];labels=[];real=0
 for r in json.loads((DATA/'corpus.json').read_text()):
  prefix=tok.encode(f"Campaign: {r['campaign']}\nSource: {r['source']}\nRecord type: {r['label']}. Interpret mixed records section by section; plans are not completed events.\n",add_special_tokens=False)
  assert len(prefix)<SEQ//2
  ids=tok.encode(r['text'],add_special_tokens=False)+[tok.eos_token_id]
  capacity=SEQ-len(prefix)
  for start in range(0,len(ids),capacity):
   block=prefix+ids[start:start+capacity];n=len(block);real+=n
   inputs.append(block+[tok.eos_token_id]*(SEQ-n));labels.append(block+[-100]*(SEQ-n))
 x=torch.tensor(inputs,dtype=torch.long);y=torch.tensor(labels,dtype=torch.long)
 torch.save((x,y),p);write(OUT/'corpus-token-counts.json',dict(real_tokens_with_repeated_labels=real,padded_tokens=x.numel(),supervised_next_tokens=int((y[:,1:]!=-100).sum()),blocks=len(x),tail_discarded=0))
 return x,y

def train_arm(arm,parent,benchmark=False):
 seed();model=load(parent);model.train();model.config.use_cache=False
 dest=OUT/arm;dest.mkdir(exist_ok=True)
 if (dest/'train-complete.json').exists():raise FileExistsError(dest)
 torch.cuda.reset_peak_memory_stats()
 if arm=='cpt' or arm.startswith('benchmark'):
  blocks,targets=cpt_blocks();examples=[(blocks[i:i+4],targets[i:i+4]) for i in range(0,len(blocks),4)];epochs=1;acc=CONFIG['cpt_accumulation'];peaklr=CONFIG['cpt_lr']
 else:
  examples=[encode_sft(r,c) for r in train for c in (False,True)];epochs=CONFIG['sft_epochs'];acc=CONFIG['sft_accumulation'];peaklr=CONFIG['sft_lr']
 total_batches=len(examples)*epochs
 if benchmark:total_batches=min(32,total_batches)
 updates=math.ceil(total_batches/acc);opt=torch.optim.AdamW(model.parameters(),lr=peaklr,weight_decay=.01,foreach=False)
 started=time.monotonic();opt.zero_grad(set_to_none=True);step=0;updates_done=0
 write(dest/'train-start.json',dict(parent=str(parent),examples=len(examples),epochs=epochs,batches=total_batches,updates=updates,accumulation=acc,peak_lr=peaklr,config=CONFIG,parameters=sum(p.numel() for p in model.parameters())))
 with (dest/'metrics.jsonl').open('w',buffering=1) as f:
  for epoch in range(epochs):
   order=torch.randperm(len(examples),generator=torch.Generator().manual_seed(SEED+epoch)).tolist()
   for idx in order:
    if step>=total_batches:break
    group=min(acc,total_batches-(step//acc)*acc)
    x,y=examples[idx]
    if x.ndim==1:x=x[None];y=y[None]
    x=x.cuda();y=y.cuda()
    with torch.autocast('cuda',dtype=torch.bfloat16):loss=model(input_ids=x,labels=y,use_cache=False).loss
    if not torch.isfinite(loss):raise RuntimeError('Nonfinite loss')
    (loss/group).backward();step+=1
    if step%acc==0 or step==total_batches:
     norm=torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
     if not torch.isfinite(norm):raise RuntimeError('Nonfinite gradient')
     updates_done+=1
     lr=peaklr*min(1.,updates_done/max(1,int(updates*.02)))*(.1+.9*(1+math.cos(math.pi*updates_done/updates))/2)
     for g in opt.param_groups:g['lr']=lr
     opt.step();opt.zero_grad(set_to_none=True)
    elapsed=time.monotonic()-started
    row=dict(batch=step,epoch=epoch+1,loss=float(loss.detach()),elapsed_seconds=elapsed,peak_gpu_bytes=torch.cuda.max_memory_allocated())
    f.write(json.dumps(row)+'\n')
    if step%50==0:print(json.dumps({'training':arm,**row}),flush=True)
    if elapsed>CONFIG['wall_limit_seconds_per_arm']:
     model.save_pretrained(dest/'interrupted');raise TimeoutError('Training wall cap reached; checkpoint saved')
    if not benchmark and arm=='cpt' and step in {len(examples)//2}:
     model.save_pretrained(dest/f'checkpoint-{step}')
 if benchmark:
  write(dest/'complete.json',dict(batches=step,seconds=time.monotonic()-started,peak_gpu_bytes=torch.cuda.max_memory_allocated(),estimated_cpt_seconds=(time.monotonic()-started)*len(examples)/step))
 else:
  model.save_pretrained(dest/'model');tok.save_pretrained(dest/'model')
  write(dest/'train-complete.json',dict(batches=step,updates=updates_done,seconds=time.monotonic()-started,peak_gpu_bytes=torch.cuda.max_memory_allocated(),parent=str(parent)))
 del opt;del model;torch.cuda.empty_cache()

def main():
 parser=argparse.ArgumentParser();parser.add_argument('action',choices=['benchmark','benchmark-corpus','corpus','all']);args=parser.parse_args()
 write(OUT/'config.json',CONFIG)
 write(OUT/f'data-hashes-{args.action}.json',{p.name:sha(p) for p in DATA.glob('*.json')})
 if args.action=='benchmark-corpus':
  train_arm('benchmark-b4',ROOT/'base',True);return
 if args.action=='benchmark':
  # Exercise actual tokenizer/template mask before any gradient step.
  x,y=encode_sft(train[0],False)
  assert tok.decode(y[y!=-100].tolist(),skip_special_tokens=True)==train[0]['answer']
  lengths=[(len(a),int((b!=-100).sum())) for r in train for a,b in [encode_sft(r,False),encode_sft(r,True)]]
  write(OUT/'mask-check.json',dict(examples=len(lengths),max_input=max(a for a,b in lengths),answer_tokens_per_epoch=sum(b for a,b in lengths),input_tokens_per_epoch=sum(a for a,b in lengths),passed=True))
  train_arm('benchmark-b4',ROOT/'base',True);return
 arms=[('baseline',ROOT/'base'),('cpt',ROOT/'base')]
 if args.action!='corpus':arms += [('sft',ROOT/'base'),('cpt-sft',OUT/'cpt/model')]
 for arm,parent in arms:
  print('START',arm,flush=True)
  if arm!='baseline':
   marker=OUT/arm/'train-complete.json'
   if marker.exists():
    assert json.loads(marker.read_text())['parent']==str(parent)
    assert json.loads((OUT/arm/'train-start.json').read_text())['config']==CONFIG
   else:train_arm(arm,parent)
  model=load(ROOT/'base' if arm=='baseline' else OUT/arm/'model')
  evaluate(model,arm);del model;torch.cuda.empty_cache()
 write(OUT/('corpus-complete.json' if args.action=='corpus' else 'complete.json'),dict(arms=[a for a,p in arms],outputs=2*len(arms)*len(evaldata)))
 print('ALL_COMPLETE',flush=True)
if __name__=='__main__':main()
