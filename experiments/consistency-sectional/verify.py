"""Verify frozen evidence, matched packets, ledger accounting, and reviewed scores."""
import collections,json,re
from pathlib import Path
from run import ROOT,SOURCE,read,write,sha,evidence_payload,render
from audit import audit
rows=[];audit_totals={a:collections.Counter() for a in ['whole','section']}
for out in sorted(p.parent for p in ROOT.glob('*/prepared.json')):
 meta=read(out/'prepared.json');done=read(out/'complete.json');src=SOURCE/out.name
 for n,h in meta['hashes'].items():assert sha(out/n)==h==sha(src/n)
 target=(out/'target.md').read_text();inp=read(out/'input.json');raw=''.join(x['text'] for x in inp['prompt'])
 context=(out/'context.txt').read_text();assert context==raw.replace(target.strip(),'[TARGET DOCUMENT OMITTED FROM SOURCE CORPUS]',1)
 us=read(out/'units.json');sources=read(out/'sources.json');records=read(out/'records.json');packets=read(out/'packets.json')
 assert ' '.join(u['text'] for u in us).split()==target.split()
 for u in us:assert target[u['start']:u['end']]==u['text']
 for s in sources:assert context[s['start']:s['end']]==s['text']
 assert sum([p['unit_ids'] for p in packets],[])==list(range(len(us)))
 hits=read(out/'mem0-enumeration.json');assert len(hits)==len(records) and {int(h['metadata']['record_id']) for h in hits}==set(range(len(records)))
 for h in hits:assert h['memory']==records[int(h['metadata']['record_id'])]['text']
 for p in packets:
  assert p['search_query']=='\n\n'.join(us[i]['text'] for i in p['unit_ids'])
  assert p['memory_ids']==sorted({int(h['metadata']['record_id']) for h in p['mem0_hits']})
  for h in p['mem0_hits']:assert h['memory']==records[int(h['metadata']['record_id'])]['text']
 sids=sorted({i for p in packets for i in p['source_ids']});mids=sorted({i for p in packets for i in p['memory_ids']})
 whole_req=read(out/'whole-check-request.json')
 assert json.loads(whole_req['user'])==evidence_payload(us,sources,records,list(range(len(us))),sids,mids)
 responses={'whole':[read(out/'whole-check-response.json')],'section':[]};audits={'whole':[],'section':[]}
 audits['whole'].append(audit(responses['whole'][0],json.loads(whole_req['user'])))
 input_sizes={'whole':[len(whole_req['user'].split())],'section':[]}
 for p in packets:
  name=f"local-{p['chunk_id']:03d}";req=read(out/(name+'-request.json'));payload=json.loads(req['user'])
  assert req['system']==whole_req['system'] and req['schema']==whole_req['schema']
  assert payload==evidence_payload(us,sources,records,p['unit_ids'],p['source_ids'],p['memory_ids'])
  r=read(out/(name+'-response.json'));responses['section'].append(r);audits['section'].append(audit(r,payload));input_sizes['section'].append(len(req['user'].split()))
 stats={}
 for a in ['whole','section']:
  ledger=read(out/(a+'-ledger.json'));checks=sum([r['checks'] for r in responses[a]],[]);issues=sum([r['issues'] for r in responses[a]],[])
  cs=[dict(candidate_id=i,**f) for i,f in enumerate(issues)];assert ledger=={'checks':checks,'candidates':cs}
  req=read(out/(a+'-reconcile-request.json'));assert json.loads(req['user'])==ledger
  rec=read(out/(a+'-reconcile-response.json'));ids=sum(rec['groups'],[]);assert len(ids)==len(cs) and set(ids)==set(range(len(cs))) and all(rec['groups'])
  cmap={c['unit_id']:c for c in checks}
  for f in rec['cross_issues']:
   assert len(set(f['unit_ids']))>=2 and set(f['unit_ids'])<=set(cmap)
   for q in [f['quote_a'],f['quote_b']]:assert q.strip() and any(q in cmap[i]['quote'] for i in f['unit_ids'])
  report=render(cs,rec['groups'],rec['cross_issues']);assert report==(out/(a+'.md')).read_text() and sha(out/(a+'.md'))==done['reports'][a]
  assert (out/(a+'-raw.md')).read_text()==render(cs,[[i] for i in range(len(cs))],[])
  # Reconciliation preserves every original candidate statement, even inside a duplicate group.
  for c in cs:
   for key in ['issue','target_quote','evidence_quote','reason','suggested_fix']:assert c[key] in report
  errs=collections.Counter(e['kind'] for x in audits[a] for e in x['errors']);audit_totals[a].update(errs)
  stats[a]={'raw_findings':len(cs),'grouped_findings':len(rec['groups']),'cross_findings':len(rec['cross_issues']),'expected_units':len(us),'checked_units':sum(x['checked_units'] for x in audits[a]),'audit_errors':dict(errs),'input_words':input_sizes[a],'unresolved_units':sum(c['status']=='unresolved' for c in checks)}
 for p in out.glob('*-call.json'):
  name=p.name.removesuffix('-call.json');receipt=read(p);assert sha(out/(name+'-request.json'))==receipt['request_sha256'] and sha(out/(name+'-response.json'))==receipt['response_sha256']
 labels=read(out/'scoring-labels.json');assert labels==read(src/'scoring-labels.json');ld={l['id']:l for l in labels};review=read(out/'score-reviewed.json');assert review['review'].strip();matches=review['matches']
 assert len(matches)==2*len(labels) and {(m['arm'],m['label_id']) for m in matches}=={(a,l['id']) for a in ['whole','section'] for l in labels}
 for m in matches:assert m['quote'].strip() and m['quote'] in (out/(m['arm']+'.md')).read_text() if m['detected'] else m['quote']==''
 for a in stats:stats[a].update({k:sum(m['arm']==a and m['detected'] and ld[m['label_id']]['kind']==k for m in matches) for k in ['true','false_positive']})
 write(out/'validation-audit.json',audits)
 rows.append({'session':out.name,'chunks':len(packets),'source_excerpts':len(sids),'retrieved_memories':len(mids),'arms':stats})
assert len(rows)==10
keys=['raw_findings','grouped_findings','cross_findings','expected_units','checked_units','unresolved_units','true','false_positive']
result={'verified_artifacts':True,'labels':{'true':15,'false_positive':64},'chunks':sum(s['chunks'] for s in rows),'totals':{a:{k:sum(s['arms'][a][k] for s in rows) for k in keys} for a in ['whole','section']},'model_compliance_errors':{a:dict(v) for a,v in audit_totals.items()},'sessions':rows}
write(ROOT/'results.json',result);write(Path('experiments/consistency-sectional/results.json'),result)
print(json.dumps({k:v for k,v in result.items() if k!='sessions'},indent=2))
