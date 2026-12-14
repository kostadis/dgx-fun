"""Audit recorded adaptive search actions and final review inputs without rerunning models."""
import json,hashlib,re
from pathlib import Path
ROOT=Path('/tmp/phandalin-sol-full-v1')
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
records=read(ROOT/'records.json');source=Path(read(ROOT/'protocol.json')['source']);assert sha(ROOT/'records.json')==sha(source/'records.json')
original=read(source/'original-request.json');units=read(ROOT/'units.json'); assert len(units)==57
assert sha(ROOT/'target.md')==read(ROOT/'protocol.json')['target_sha256']
assert ' '.join(u['text'] for u in units).split()==(ROOT/'target.md').read_text().split()
results=[]
for trial in [u['unit_id'] for u in units if u['unit_id'] not in {0,1,55,56}]:
 out=ROOT/f'unit-{trial:03d}';target=units[trial]['text'];searches=read(out/'searches.json');selected=set();queries=[];calls=[]
 for p in sorted(out.glob('action-*.json')):
  action=read(p);turn=int(p.stem.split('-')[-1]);raw=(out/f'plan-{turn}'/'response.txt').read_text().strip()
  if raw.startswith('```'):raw=re.sub(r'^```(?:json)?\s*|\s*```$','',raw)
  assert json.loads(raw)==action
  if action['action']=='search':queries.extend((turn,q) for q in action['queries'])
 assert queries==[(s['round'],s['query']) for s in searches]
 for search in searches:
  assert len(search['results'])==4
  for hit in search['results']:
   i=int(hit['metadata']['record_id']);assert hit['memory']==records[i]['memory'];selected.add(i)
 retrieval=read(out/'retrieval.json');assert sorted(selected)==retrieval['selected_ids']
 context='## Campaign Context\n\n'+'\n\n---\n\n'.join(records[i]['memory'] for i in sorted(selected));review=read(out/'review/request.json')
 assert review['messages']==[{'role':'system','content':original['system']},{'role':'user','content':context+'\n\n---\n\n## Document to Check\n\n'+target}]
 for d in sorted(p for p in out.iterdir() if p.is_dir()):
  receipt=read(d/'receipt.json');request=read(d/'request.json');assert sha(d/'request.json')==receipt['request_sha256'];assert sha(d/'response.txt')==receipt['response_sha256'];assert receipt['reasoning_effort']=='medium' and request['model']=='gpt-6.1-sol'
  assert 'reasoning_effort=medium (explicit)' in (d/'backend.log').read_text()
  assert request['system']==request['messages'][0]['content']
  expected=request['messages'][1]['content'] if len(request['messages'])==2 else json.dumps({'conversation':request['messages'][1:]},ensure_ascii=False)
  assert request['user']==expected
  calls.append({'call':d.name,**receipt})
 assert (out/'report.md').read_bytes()==(out/'review/response.txt').read_bytes()
 score={}
 results.append({'trial':trial,**read(out/'trial.json'),'alias_protection_retrieved':107 in selected,'score':score,'calls':calls})
(ROOT/'verification.json').write_text(json.dumps({'passed':True,'content_units':53,'structural_units':4,'model_actions_verified':True,'exact_hits_verified':True,'final_context_verified':True,'transport_and_hashes_verified':True},indent=2))
(ROOT/'results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False));Path('experiments/storm-to-phandalin/sol-full-results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
print('Verified',len(results),'content units;',sum(len(r['calls']) for r in results),'model calls')
(ROOT/'reports.md').write_text('\n\n'.join(f"# Unit {r['trial']}\n\n"+(ROOT/f"unit-{r['trial']:03d}"/'report.md').read_text() for r in results))
