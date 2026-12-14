"""Finite Gemma campaign LoRA pilot; no network or serving ports required."""
import os,json,time,math,hashlib,random
from pathlib import Path
os.environ['TOKENIZERS_PARALLELISM']='false'
import torch, transformers, peft
from transformers import AutoTokenizer,AutoModelForMultimodalLM
from peft import LoraConfig,get_peft_model
R=Path('/trial');O=R/'results';O.mkdir(exist_ok=True)
def save(name,x):(O/name).write_text(json.dumps(x,indent=2))
def seed():random.seed(604);torch.manual_seed(604);torch.cuda.manual_seed_all(604)
torch.set_num_threads(8);seed()
train=json.loads((R/'data/train.json').read_text());questions=json.loads((R/'data/questions.json').read_text())
tok=AutoTokenizer.from_pretrained(R/'base',local_files_only=True)
def messages(q):return [{'role':'system','content':'Answer this campaign-world question accurately and briefly. Distinguish played events, reported beliefs, GM secrets and future plans. If unknown, say so. Do not invent facts or references.'},{'role':'user','content':q}]
def prefix(q):return tok.apply_chat_template(messages(q),tokenize=True,add_generation_prompt=True,enable_thinking=False,return_dict=False)
examples=[]
for r in train:
 q=f"Campaign: {r['campaign']}\nQuestion or situation: {r['prompt']}"
 if r['kind']=='roleplay':q=f"Portray {r['actor']} in 1–3 sentences of first-person dialogue. Hypothetical scene, not historical canon. Timeline: {r['timeline']}\n"+q
 if r['kind']=='hypothesis':q='Propose a concise new possibility; explicitly mark it hypothetical, not an event that happened.\n'+q
 a=prefix(q)
 full=tok.apply_chat_template(messages(q)+[{'role':'assistant','content':r['answer']}],tokenize=True,add_generation_prompt=False,enable_thinking=False,return_dict=False)
 assert full[:len(a)]==a,('template prefix mismatch',r['id'])
 assert len(full)<=2048,(r['id'],len(full))
 assert len(full)>len(a)
 examples.append((torch.tensor(full),torch.tensor([-100]*len(a)+full[len(a):])))
save('encoding.json',dict(examples=len(examples),max_length=max(len(a) for a,b in examples),input_tokens=sum(len(a) for a,b in examples),target_tokens=sum(int((b!=-100).sum()) for a,b in examples),mask_check=True))
t=time.monotonic()
model=AutoModelForMultimodalLM.from_pretrained(R/'base',local_files_only=True,dtype=torch.bfloat16,attn_implementation={'text_config':'sdpa','vision_config':'eager','audio_config':'eager'},device_map={'':'cuda'})
save('load.json',dict(seconds=time.monotonic()-t,torch=torch.__version__,transformers=transformers.__version__,peft=peft.__version__,parameters=sum(p.numel() for p in model.parameters()),input_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (R/'data').glob('*.json')}))
@torch.inference_mode()
def evaluate(arm):
 model.eval();model.config.use_cache=True;rows=[]
 for q in questions:
  ids=torch.tensor([prefix(q['question'])],device='cuda');torch.cuda.synchronize();t=time.monotonic()
  out=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=120,do_sample=False,use_cache=True,pad_token_id=tok.pad_token_id)
  torch.cuda.synchronize();new=out[0,len(ids[0]):].tolist()
  row=dict(id=q['id'],question=q['question'],answer=tok.decode(new,skip_special_tokens=True),input_tokens=ids.shape[1],output_tokens=len(new),seconds=time.monotonic()-t,finish_reason='length' if len(new)==120 else 'stop')
  rows.append(row);print(json.dumps({'arm':arm,**row}),flush=True)
 save(arm+'-suggestions.json',rows)
evaluate('base')
seed();model=get_peft_model(model,LoraConfig(r=16,lora_alpha=32,lora_dropout=0.,bias='none',target_modules=['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'],exclude_modules=r'model\.(vision_tower|audio_tower)\..*',task_type='CAUSAL_LM'))
model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});model.enable_input_require_grads();model.config.use_cache=False;model.train()
params=[p for p in model.parameters() if p.requires_grad]
save('train-start.json',dict(examples=len(examples),epochs=1,rank=16,alpha=32,learning_rate=0.0002,accumulation=4,seed=604,trainable_parameters=sum(p.numel() for p in params),trainable_names=[n for n,p in model.named_parameters() if p.requires_grad]))
opt=torch.optim.AdamW(params,lr=0.0002,weight_decay=.01,foreach=False);opt.zero_grad(set_to_none=True)
order=torch.randperm(len(examples),generator=torch.Generator().manual_seed(604)).tolist();start=time.monotonic();torch.cuda.reset_peak_memory_stats()
with (O/'metrics.jsonl').open('w',buffering=1) as log:
 for step,i in enumerate(order,1):
  x,y=examples[i];x=x[None].cuda();y=y[None].cuda();group=min(4,len(order)-((step-1)//4)*4)
  loss=model(input_ids=x,attention_mask=torch.ones_like(x),labels=y,use_cache=False).loss
  assert torch.isfinite(loss),('nonfinite loss',step)
  (loss/group).backward()
  if step%4==0 or step==len(order):
   norm=torch.nn.utils.clip_grad_norm_(params,1.);assert torch.isfinite(norm)
   progress=step/len(order);lr=.0002*min(1.,progress/.05)*(.1+.9*(1+math.cos(math.pi*progress))/2)
   for g in opt.param_groups:g['lr']=lr
   opt.step();opt.zero_grad(set_to_none=True)
  elapsed=time.monotonic()-start
  row=dict(step=step,loss=float(loss.detach()),seconds=elapsed,peak_gpu_bytes=torch.cuda.max_memory_allocated());log.write(json.dumps(row)+'\n')
  if step<=3 or step%20==0:print(json.dumps(row),flush=True)
  if elapsed>10800:
   model.save_pretrained(O/'interrupted-adapter');raise TimeoutError('3-hour cap')
model.save_pretrained(O/'adapter');tok.save_pretrained(O/'adapter')
save('train-complete.json',dict(steps=len(order),seconds=time.monotonic()-start,peak_gpu_bytes=torch.cuda.max_memory_allocated()))
del opt;torch.cuda.empty_cache();model.gradient_checkpointing_disable();evaluate('sft')
save('complete.json',dict(success=True));print('EXPERIMENT_COMPLETE',flush=True)
