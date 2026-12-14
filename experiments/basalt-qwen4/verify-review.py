"""Offline integrity/usage audit; does not score model judgments."""
from pathlib import Path
import hashlib,json,statistics
r=Path('/tmp/phandalin-basalt-full-nothink-v1')
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=read(r/'payload.json');old=read(Path('/home/kostadis/data/decision-eval/phandalin-qwen4-full-nothink-v1/payload.json'))
assert p['messages']==old['messages'] and p['max_tokens']==old['max_tokens']==32000
assert p['model']=='qwen4-basalt-trial'
assert {k:v for k,v in p.items() if k!='model'}=={k:v for k,v in old.items() if k!='model'}
assert p['chat_template_kwargs']=={'enable_thinking':False}
assert p['temperature']==.7 and p['top_p']==.8 and p['presence_penalty']==1.5
assert sha(r/'target.md')=='49e7ee740f1f51487e0e11774ffff7aafc07d5a39f0eab9903ac3454f3e965dc'
rows=[]
for n in [i for i in range(1,4) if (r/f'trial-{i}'/'receipt.json').exists()]:
 out=r/f'trial-{n}';receipt=read(out/'receipt.json');content=[];reasoning=[];usage=None;finish=None
 for line in (out/'events.jsonl').read_text().splitlines():
  e=json.loads(line)
  if e.get('usage'):usage=e['usage']
  for x in e.get('choices',[]):
   delta=x.get('delta',{});content.append(delta.get('content') or '');reasoning.append(delta.get('reasoning_content') or delta.get('reasoning') or '')
   if x.get('finish_reason'):finish=x['finish_reason']
 assert ''.join(content)==(out/'response.md').read_text()
 assert ''.join(reasoning)==(out/'reasoning.txt').read_text()
 assert usage==receipt['usage'] and finish==receipt['finish_reason']
 assert sha(out/'response.md')==receipt['response_sha256'] and sha(r/'payload.json')==receipt['payload_sha256']
 assert usage['prompt_tokens']+p['max_tokens']<=1048576
 rows.append({'trial':n,**receipt,'normal_stop':finish=='stop'})
summary={'trials':rows,'target_words':3702,'payload_identical_to_vllm_except_model_id':True,'runtime_precision_and_drafting_changed':True,'total_seconds':sum(x['seconds'] for x in rows),'median_seconds':statistics.median(x['seconds'] for x in rows),'normal_stops':sum(x['normal_stop'] for x in rows),'planned_trials':3,'attempted_trials':len(rows),'unattempted_trials':[i for i in range(1,4) if not (r/f'trial-{i}'/'receipt.json').exists()]}
(r/'verification.json').write_text(json.dumps(summary,indent=2));Path('experiments/basalt-qwen4/review-results.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
