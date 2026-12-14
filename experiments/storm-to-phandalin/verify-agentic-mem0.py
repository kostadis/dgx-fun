"""Audit recorded adaptive search actions and final review inputs without rerunning models."""
import json,hashlib,re
from pathlib import Path
ROOT=Path('/tmp/phandalin-agentic-mem0-v1')
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
records=read(ROOT/'records.json');source=Path(read(ROOT/'protocol.json')['source']);assert sha(ROOT/'records.json')==sha(source/'records.json')
original=read(source/'original-request.json');target=(ROOT/'target.md').read_text();assert target==original['user'].split('## Document to Check\n\n')[-1]
results=[]
for trial in range(1,4):
 out=ROOT/f'trial-{trial}';searches=read(out/'searches.json');selected=set();queries=[];calls=[]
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
  receipt=read(d/'receipt.json');request=read(d/'request.json');assert sha(d/'request.json')==receipt['request_sha256'];assert sha(d/'response.txt')==receipt['response_sha256'];assert receipt['finish_reason']=='stop';assert request['chat_template_kwargs']['enable_thinking'] is True
  assert receipt['usage']['prompt_tokens']+request['max_tokens']<=262144
  events=[json.loads(line) for line in (d/'events.jsonl').read_text().splitlines()]
  text=''.join(c.get('delta',{}).get('content') or '' for e in events for c in e.get('choices',[]));assert text==(d/'response.txt').read_text()
  calls.append({'call':d.name,**receipt})
 assert (out/'report.md').read_bytes()==(out/'review/response.txt').read_bytes()
 score=read(out/'score-reviewed.json')
 for key in ['repair_location','restoration_scope']:
  if score[key]['detected']:assert score[key]['quote'] in (out/'report.md').read_text()
 results.append({'trial':trial,**read(out/'trial.json'),'alias_protection_retrieved':107 in selected,'score':score,'calls':calls})
(ROOT/'verification.json').write_text(json.dumps({'passed':True,'trials':3,'model_actions_verified':True,'exact_hits_verified':True,'final_context_verified':True,'stream_hashes_verified':True},indent=2))
(ROOT/'results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False));Path('experiments/storm-to-phandalin/agentic-results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
for r in results:print(r['trial'],r['queries'],'queries',r['selected_records'],'records',round(r['seconds'],1),'seconds',r['score'])
