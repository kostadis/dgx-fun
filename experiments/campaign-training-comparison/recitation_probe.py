"""Post-hoc diagnostic only: exact seen questions, excluded from frozen scores."""
import json,time
import torch
import run
selected=['train-fact-001','train-fact-003','train-fact-019','train-fact-028','train-fact-060']
rows=[r for r in run.train if r['id'] in selected]
assert len(rows)==5
out=[]
for arm in ['baseline','sft','cpt-sft']:
 m=run.load(run.ROOT/'base' if arm=='baseline' else run.OUT/arm/'model');m.eval()
 for i,r in enumerate(rows):
  x=run.tok.apply_chat_template(run.messages(r,False),tokenize=True,add_generation_prompt=True,enable_thinking=False,return_tensors='pt',return_dict=False).cuda()
  torch.manual_seed(604+i);torch.cuda.manual_seed_all(604+i)
  with torch.inference_mode(),torch.autocast('cuda',dtype=torch.bfloat16):
   y=m.generate(x,max_new_tokens=120,do_sample=True,temperature=.7,top_p=.9,top_k=20,pad_token_id=run.tok.eos_token_id,eos_token_id=run.tok.eos_token_id)
  ids=y[0,x.shape[1]:].tolist()
  out.append(dict(arm=arm,id=r['id'],question=r['prompt'],training_answer=r['answer'],generated=run.tok.decode(ids,skip_special_tokens=True),finish_reason='stop' if ids[-1]==run.tok.eos_token_id else 'length'))
 del m;torch.cuda.empty_cache()
(run.OUT/'recitation-probe.json').write_text(json.dumps(dict(post_hoc=True,included_in_main_scores=False,rows=out),indent=2))
print('Recitation probe complete:',len(out),'outputs')
