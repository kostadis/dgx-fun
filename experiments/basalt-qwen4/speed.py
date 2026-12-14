"""Matched fixed-prompt streaming throughput, not answer-quality scoring."""
import argparse,json,time,urllib.request
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--base',required=True);ap.add_argument('--model',required=True);ap.add_argument('--out',required=True);ap.add_argument('--key-file');a=ap.parse_args()
r=Path(a.out);r.mkdir(exist_ok=False,parents=True)
headers={'Content-Type':'application/json'}
if a.key_file:headers['Authorization']='Bearer '+Path(a.key_file).read_text().strip()
prompts={'prose':'Write a detailed 1000-word guide to distributed cache design, including invalidation, consistency, eviction, failure handling, and concrete examples.','code':'Write a complete Python implementation of a thread-safe LRU cache with TTL, followed by comprehensive unittest tests. Include explanation after the code.','structured':'Return only a JSON array of 100 fictional library books, each with sequential integer id, title, author, year, and a list of three tags. Use varied realistic values.'}
results=[]
for name,prompt in prompts.items():
 for rep in (1,2):
  p={'model':a.model,'messages':[{'role':'user','content':prompt}],'temperature':0,'seed':604,'max_tokens':384,'chat_template_kwargs':{'enable_thinking':False},'stream':True,'stream_options':{'include_usage':True}}
  prefix=f'{name}-{rep}';(r/(prefix+'-request.json')).write_text(json.dumps(p,indent=2));start=time.monotonic();first=None;parts=[];reasoning=[];usage=None;finish=None
  req=urllib.request.Request(a.base+'/v1/chat/completions',data=json.dumps(p).encode(),headers=headers)
  with urllib.request.urlopen(req,timeout=600) as resp,(r/(prefix+'-events.jsonl')).open('w') as log:
   for raw in resp:
    line=raw.decode().strip()
    if not line.startswith('data:'):continue
    data=line[5:].strip()
    if data=='[DONE]':break
    e=json.loads(data);log.write(json.dumps(e)+'\n');log.flush()
    if e.get('usage'):usage=e['usage']
    for c in e.get('choices',[]):
     d=c.get('delta',{});chunk=d.get('content') or '';think=d.get('reasoning_content') or d.get('reasoning') or ''
     if (chunk or think) and first is None:first=time.monotonic()-start
     parts.append(chunk);reasoning.append(think)
     if c.get('finish_reason'):finish=c['finish_reason']
  elapsed=time.monotonic()-start;assert usage and first is not None and not ''.join(reasoning)
  result={'name':name,'repeat':rep,'seconds':elapsed,'first_token_seconds':first,'usage':usage,'finish_reason':finish,'wall_tokens_per_second':usage['completion_tokens']/elapsed,'generation_tokens_per_second_approx':(usage['completion_tokens']-1)/(elapsed-first)}
  (r/(prefix+'-response.txt')).write_text(''.join(parts));results.append(result);(r/'results.json').write_text(json.dumps(results,indent=2));print(json.dumps(result),flush=True)
