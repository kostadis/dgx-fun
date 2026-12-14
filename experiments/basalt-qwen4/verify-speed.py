import json,statistics
from pathlib import Path
v=Path('/tmp/basalt-qwen4-vllm-speed');b=Path('/tmp/basalt-qwen4-basalt-speed')
rows=[]
for name in ('prose','code','structured'):
 for rep in (1,2):
  key=f'{name}-{rep}';p=json.loads((v/f'{key}-request.json').read_text());q=json.loads((b/f'{key}-request.json').read_text());assert {k:x for k,x in p.items() if k!='model'}=={k:x for k,x in q.items() if k!='model'}
  for root in (v,b):
   parts=[];usage=None;finish=None
   for line in (root/f'{key}-events.jsonl').read_text().splitlines():
    e=json.loads(line)
    if e.get('usage'):usage=e['usage']
    for c in e.get('choices',[]):
     d=c.get('delta',{});assert not(d.get('reasoning') or d.get('reasoning_content'));parts.append(d.get('content') or '')
     if c.get('finish_reason'):finish=c['finish_reason']
   assert ''.join(parts)==(root/f'{key}-response.txt').read_text()
   assert usage['completion_tokens']==384 and finish=='length'
   r=next(x for x in json.loads((root/'results.json').read_text()) if x['name']==name and x['repeat']==rep);assert usage==r['usage'];assert abs(r['wall_tokens_per_second']-384/r['seconds'])<1e-8
  vr=next(x for x in json.loads((v/'results.json').read_text()) if x['name']==name and x['repeat']==rep);br=next(x for x in json.loads((b/'results.json').read_text()) if x['name']==name and x['repeat']==rep)
  assert vr['usage']['prompt_tokens']==br['usage']['prompt_tokens']
  rows.append({'name':name,'repeat':rep,'vllm':vr,'basalt':br,'wall_speedup':vr['seconds']/br['seconds']})
result={'integrity_passed':True,'rows':rows,'median_wall_speedup':statistics.median(r['wall_speedup'] for r in rows)}
Path('experiments/basalt-qwen4/speed-results.json').write_text(json.dumps(result,indent=2));print('Matched payloads, SSE, usage, output lengths verified; median wall speedup',result['median_wall_speedup'])
