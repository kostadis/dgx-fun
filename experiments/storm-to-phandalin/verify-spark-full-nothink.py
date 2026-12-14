"""Offline integrity/usage audit; does not score model judgments."""
from pathlib import Path
import hashlib,json,statistics
r=Path('/tmp/phandalin-spark-full-nothink-v1')
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=read(r/'payload.json');old=read(Path('/home/kostadis/data/decision-eval/phandalin-spark-full-v1/payload.json'))
assert old['chat_template_kwargs']=={'enable_thinking':True}
assert p['chat_template_kwargs']=={'enable_thinking':False}
old['chat_template_kwargs']['enable_thinking']=False
assert old==p, 'More than thinking toggle changed'
sep='\n\n---\n\n## Document to Check\n\n'
a,b=old['messages'][1]['content'].split(sep);c,d=p['messages'][1]['content'].split(sep)
assert a==c and d==(r/'target.md').read_text() and len(d.split())==3702
assert sha(r/'target.md')=='49e7ee740f1f51487e0e11774ffff7aafc07d5a39f0eab9903ac3454f3e965dc'
assert old['messages'][0]==p['messages'][0]
for k in old:
 if k!='messages':assert old[k]==p[k],k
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
 assert usage['prompt_tokens']+p['max_tokens']<=262144
 rows.append({'trial':n,**receipt,'normal_stop':finish=='stop'})
summary={'trials':rows,'target_words':3702,'context_identical_to_thinking_full':True,'settings_identical_except_thinking':True,'total_seconds':sum(x['seconds'] for x in rows),'median_seconds':statistics.median(x['seconds'] for x in rows),'normal_stops':sum(x['normal_stop'] for x in rows),'planned_trials':3,'attempted_trials':len(rows),'unattempted_trials':[i for i in range(1,4) if not (r/f'trial-{i}'/'receipt.json').exists()]}
(r/'verification.json').write_text(json.dumps(summary,indent=2));Path('experiments/storm-to-phandalin/spark-full-nothink-results.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
