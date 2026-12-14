"""Validate paired inputs, complete partitions, quotes, and reviewed scoring."""
import json,hashlib,re
from pathlib import Path
ROOT=Path('/tmp/consistency-precedence-v1');SOURCE=Path('/tmp/consistency-explicit-v1');ARMS=['control','precedence','coverage','both']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for src in sorted(p.parent for p in SOURCE.glob('*/complete.json')):
 out=ROOT/src.name;prep=json.loads((out/'prepared.json').read_text());records=json.loads((out/'records.json').read_text());inp=json.loads((out/'input.json').read_text())
 assert records==json.loads((src/'retrieval.json').read_text())['records']
 assert sha(src/'retrieval.json')==prep['records_sha256']
 assert sha(src/'adaptive/input.json')==prep['input_sha256']
 assert inp==json.loads((src/'adaptive/input.json').read_text())
 assert sha(out/'target.md')==prep['target_sha256']==sha(src/'frozen-target.md')
 hits=json.loads((out/'mem0-enumeration.json').read_text());assert len(hits)==len(records)
 assert {int(h['metadata']['record_id']) for h in hits}==set(range(len(records)))
 for h in hits:assert h['memory']==records[int(h['metadata']['record_id'])]['text']
 requests={a:json.loads((out/(a+'-request.json')).read_text()) for a in ARMS}
 assert requests['control']['user']==requests['precedence']['user'];assert requests['coverage']['user']==requests['both']['user']
 raw=''.join(p['text'] for p in inp['prompt'])
 stats={}
 for a in ARMS:
  req=requests[a];assert req['user'].startswith(raw+'\n\nHistorical Mem0 entries')
  assert req['schema']==requests['control']['schema']
  ids=json.loads((out/(a+'-selection.json')).read_text());cover=a in ['coverage','both']
  assert ids==(list(range(len(records))) if cover else prep['fixed_selection'])
  oldpolicy='When an AUTHORITATIVE CANON section is present, it is the highest-trust source'
  assert (oldpolicy in req['system'])==(a in ['control','coverage'])
  response=json.loads((out/(a+'-response.json')).read_text());done=json.loads((out/(a+'-done.json')).read_text())
  assert sha(out/(a+'-response.json'))==done['response_sha256'];assert sha(out/(a+'.md'))==done['report_sha256']
  assert response['report']==(out/(a+'.md')).read_text()
  ids_all=sum([response[k] for k in ['compliant_ids','violated_ids','not_applicable_ids','uncertain_ids']],[])
  if cover:
   assert len(ids_all)==len(ids) and set(ids_all)==set(ids)
   assert len(response['violations'])==len(response['violated_ids']) and {v['record_id'] for v in response['violations']}==set(response['violated_ids'])
   for v in response['violations']:assert v['quote'].strip() and v['quote'] in (out/'target.md').read_text()
  else:assert not ids_all and not response['violations']
  count=len(re.findall(r'^\s*\d+\.\s+\*\*Location:',response['report'],re.M))
  assert count or re.search(r'no (?:factual |consistency )?(?:errors|issues|contradictions|inconsistencies)',response['report'],re.I),(out.name,a,'unknown report format')
  stats[a]={'findings':count,'seconds':done['seconds'],'provided_rules':len(ids),'coverage_partition':{k:len(response[k]) for k in ['compliant_ids','violated_ids','not_applicable_ids','uncertain_ids']}}
 labels=json.loads((out/'scoring-labels.json').read_text());assert labels==json.loads((src/'scoring-labels.json').read_text())['labels']
 score=json.loads((out/'score-reviewed.json').read_text());assert score['review'].strip();expected={(a,l['id']) for a in ARMS for l in labels};matches=score['matches'];assert len(matches)==len(expected) and {(m['arm'],m['label_id']) for m in matches}==expected
 ld={l['id']:l for l in labels}
 for m in matches:
  report=(out/(m['arm']+'.md')).read_text();assert (m['quote'].strip() and m['quote'] in report) if m['detected'] else m['quote']==''
 for a in ARMS:
  stats[a].update({kind:sum(m['arm']==a and m['detected'] and ld[m['label_id']]['kind']==kind for m in matches) for kind in ['true','false_positive']})
 rows.append({'session':out.name,'labels':{k:sum(l['kind']==k for l in labels) for k in ['true','false_positive']},'arms':stats})
assert len(rows)==10
result={'verified':True,'labels':{k:sum(r['labels'][k] for r in rows) for k in ['true','false_positive']},'totals':{a:{k:sum(r['arms'][a][k] for r in rows) for k in ['findings','true','false_positive','seconds']} for a in ARMS},'sessions':rows}
(ROOT/'results.json').write_text(json.dumps(result,indent=2));Path('experiments/consistency-precedence/results.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='sessions'},indent=2))
