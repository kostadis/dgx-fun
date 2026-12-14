"""Verify experiment integrity and summarize reviewed historical-label matches."""
import hashlib,json,re
from pathlib import Path
ROOT=Path('/tmp/consistency-two-pass-v1');SOURCE=Path('/tmp/consistency-precedence-v1')
ARMS=['fresh_combined','discovery','filtered']
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for out in sorted(p.parent for p in ROOT.glob('*/prepared.json')):
 src=SOURCE/out.name;prep=read(out/'prepared.json');done=read(out/'complete.json')
 for name,h in prep['hashes'].items():assert sha(out/name)==h==sha(src/name)
 records=read(out/'records.json');hits=read(out/'mem0-enumeration.json')
 assert len(hits)==len(records) and {int(h['metadata']['record_id']) for h in hits}==set(range(len(records)))
 for h in hits:assert h['memory']==records[int(h['metadata']['record_id'])]['text']
 inp=read(out/'input.json');raw=''.join(p['text'] for p in inp['prompt'])
 assert read(out/'fresh_combined-request.json')==read(src/'both-request.json')
 disc=read(src/'precedence-request.json');disc['user']=raw
 assert read(out/'discovery-request.json')==disc
 for a in ['fresh_combined','discovery','filter']:
  call=read(out/(a+'-call.json'));assert sha(out/(a+'-request.json'))==call['request_sha256'] and sha(out/(a+'-response.json'))==call['response_sha256']
 for a in ['fresh_combined','discovery']:
  response=read(out/(a+'-response.json'));assert response['report']==(out/(a+'.md')).read_text()
  ids=sum([response[k] for k in ['compliant_ids','violated_ids','not_applicable_ids','uncertain_ids']],[])
  if a=='fresh_combined':
   assert len(ids)==len(records) and set(ids)==set(range(len(records)))
   vs=response['violations'];assert len(vs)==len(response['violated_ids']) and {v['record_id'] for v in vs}==set(response['violated_ids'])
   for v in vs:assert v['quote'].strip() and v['quote'] in (out/'target.md').read_text()
  else:assert not ids and not response['violations']
 cs=read(out/'candidates.json');report=(out/'discovery.md').read_text()
 assert [c['candidate_id'] for c in cs]==list(range(len(cs)))
 assert len(cs)==len(re.findall(r'^\s*\d+\.\s+\*\*Location:',report,re.M))
 for c in cs:assert c['text'] in report
 req=read(out/'filter-request.json');payload=json.loads(req['user'])
 assert payload['original_document_and_context']==raw and payload['candidates']==cs
 assert payload['mem0_entries']==[{'record_id':i,'source':r['source'],'text':r['text']} for i,r in enumerate(records)]
 ds=read(out/'filter-response.json')['decisions'];byid={d['candidate_id']:d for d in ds}
 assert len(ds)==len(cs) and set(byid)==set(range(len(cs)))
 for d in ds:
  assert d['reason'].strip() and set(d['memory_ids'])<=set(range(len(records)))
  q=d['evidence_quote'];assert d['decision']!='suppress' or q.strip()
  if q:assert q in raw or any(q in records[i]['text'] for i in d['memory_ids'])
 kept=[c['text'] for c in cs if byid[c['candidate_id']]['decision']!='suppress']
 assert (out/'filtered.md').read_text()==('\n\n'.join(kept) if kept else 'No factual errors found after ruling review.')
 labels=read(out/'scoring-labels.json');assert labels==read(src/'scoring-labels.json');ld={l['id']:l for l in labels}
 score=read(out/'score-reviewed.json');assert score['review'].strip();ms=score['matches']
 assert len(ms)==len(ARMS)*len(labels) and {(m['arm'],m['label_id']) for m in ms}=={(a,l['id']) for a in ARMS for l in labels}
 for m in ms:
  assert m['quote'].strip() and m['quote'] in (out/(m['arm']+'.md')).read_text() if m['detected'] else m['quote']==''
 # Filtering cannot add a detection: exact original candidate subset only.
 detected={a:{m['label_id'] for m in ms if m['arm']==a and m['detected']} for a in ARMS}
 assert detected['filtered']<=detected['discovery'],(out.name,'inconsistent scoring')
 stats={}
 for a in ARMS:
  assert sha(out/(a+'.md'))==done['reports'][a]
  report=(out/(a+'.md')).read_text();n=len(re.findall(r'^\s*\d+\.\s+\*\*Location:',report,re.M))
  assert n or re.search(r'no (?:factual |consistency )?(?:errors|issues|contradictions|inconsistencies)',report,re.I)
  stats[a]={'findings':n,**{k:sum(ld[i]['kind']==k for i in detected[a]) for k in ['true','false_positive']}}
 rows.append({'session':out.name,'arms':stats,'decisions':done['decisions'],'removed_labels':sorted(detected['discovery']-detected['filtered'])})
assert len(rows)==10
result={'verified':True,'labels':{'true':15,'false_positive':64},'totals':{a:{k:sum(s['arms'][a][k] for s in rows) for k in ['findings','true','false_positive']} for a in ARMS},'decisions':{k:sum(s['decisions'][k] for s in rows) for k in ['keep','suppress','uncertain']},'sessions':rows}
write=json.dumps(result,indent=2);(ROOT/'results.json').write_text(write);Path('experiments/consistency-two-pass/results.json').write_text(write)
print(json.dumps({k:v for k,v in result.items() if k!='sessions'},indent=2))
