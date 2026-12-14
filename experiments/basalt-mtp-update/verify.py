import json,hashlib,shutil
from pathlib import Path
names=['dflash-baseline','spec8','spec2','dflash-return'];roots={name:Path('/tmp/mtp-update-'+name) for name in names};report={}
for name,r in roots.items():
 rows=json.loads((r/'results.json').read_text());assert len(rows)==6
 for row in rows:
  k=f"{row['name']}-{row['repeat']}";p=json.loads((r/(k+'-request.json')).read_text());original=json.loads((roots['dflash-baseline']/(k+'-request.json')).read_text());assert {k:v for k,v in p.items() if k!='model'}=={k:v for k,v in original.items() if k!='model'}
  parts=[];usage=None;finish=None
  for line in (r/(k+'-events.jsonl')).read_text().splitlines():
   e=json.loads(line)
   if e.get('usage'):usage=e['usage']
   for c in e.get('choices',[]):
    d=c.get('delta',{});assert not(d.get('reasoning') or d.get('reasoning_content'));parts.append(d.get('content') or '')
    if c.get('finish_reason'):finish=c['finish_reason']
  assert ''.join(parts)==(r/(k+'-response.txt')).read_text();assert usage==row['usage'] and usage['completion_tokens']==384 and finish=='length'
  row['exact_match_to_baseline']=(r/(k+'-response.txt')).read_bytes()==(roots['dflash-baseline']/(k+'-response.txt')).read_bytes()
 report[name]=rows
out=Path('experiments/basalt-mtp-update');(out/'results.json').write_text(json.dumps(report,indent=2))
for name,rows in report.items():print(name,[(r['name'],r['repeat'],round(r['wall_tokens_per_second'],1)) for r in rows], 'matches',sum(r['exact_match_to_baseline'] for r in rows))
r=Path('/tmp/mtp-update-context-smoke');x=json.loads((r/'result.json').read_text());assert x['correct_facts']==5 and x['finish_reason']=='stop' and x['usage']['prompt_tokens']==x['prompt_count_preflight']==28335
assert hashlib.sha256((r/'payload.json').read_bytes()).hexdigest()==x['payload_sha256']
print('PASS: matched requests, streaming outputs, usage, lengths and retrieval receipt')
