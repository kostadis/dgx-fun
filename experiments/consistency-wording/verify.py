"""Validate paired replay artifacts and manually reviewed historical scoring."""
import collections,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'consistency-sectional'))
from run import read,write,sha,render,RECON_SYSTEM,RECON
from audit import audit
ROOT=Path('/tmp/consistency-wording-v1');SOURCE=Path('/tmp/consistency-sectional-v1')
detailed=read(Path('experiments/hall-of-stone/requests/paragraph_mixed_detailed-1.json'))['system']
manifest=read(ROOT/'manifest.json');assert len(manifest)==101
for m in manifest:
 name=m['name']+'.json';src=SOURCE/m['session']/name;dst=ROOT/m['session']/name
 assert sha(src)==m['baseline_sha256'] and sha(dst)==m['treatment_sha256']
 old,new=read(src),read(dst);assert old['schema']==new['schema'] and old['user']==new['user'] and new['system']==detailed and detailed.startswith(old['system'])
rows=[]
for out in sorted(p.parent for p in ROOT.glob('*/target.md')):
 done=read(out/'complete.json');src=SOURCE/out.name
 for n in ['target.md','units.json','sources.json','records.json','packets.json','scoring-labels.json']:assert sha(out/n)==sha(src/n)
 assert sha(out/'baseline-section.md')==sha(src/'section.md')
 assert sha(out/'baseline-score-reviewed.json')==sha(src/'score-reviewed.json')
 responses=[];audits=[]
 for p in sorted(out.glob('local-*-request.json')):
  name=p.name.removesuffix('-request.json');r=read(out/(name+'-response.json'));responses.append(r);audits.append(audit(r,json.loads(read(p)['user'])))
 checks=sum([r['checks'] for r in responses],[]);issues=sum([r['issues'] for r in responses],[]);cs=[dict(candidate_id=i,**f) for i,f in enumerate(issues)]
 ledger=read(out/'section-ledger.json');assert ledger=={'checks':checks,'candidates':cs}
 req=read(out/'section-reconcile-request.json');assert req['system']==RECON_SYSTEM and req['schema']==RECON and json.loads(req['user'])==ledger
 rec=read(out/'section-reconcile-response.json');ids=sum(rec['groups'],[]);assert len(ids)==len(cs) and set(ids)==set(range(len(cs))) and all(rec['groups'])
 cmap={c['unit_id']:c for c in checks}
 for f in rec['cross_issues']:
  assert len(set(f['unit_ids']))>=2 and set(f['unit_ids'])<=set(cmap)
  for q in [f['quote_a'],f['quote_b']]:assert q.strip() and any(q in cmap[i]['quote'] for i in f['unit_ids'])
 report=(out/'section.md').read_text();assert report==render(cs,rec['groups'],rec['cross_issues']) and sha(out/'section.md')==done['report_sha256']
 assert (out/'section-raw.md').read_text()==render(cs,[[i] for i in range(len(cs))],[])
 for c in cs:
  for k in ['issue','target_quote','evidence_quote','reason','suggested_fix']:assert c[k] in report
 receipts=list(out.glob('*-call.json'));assert len(receipts)==len(responses)+1
 for p in receipts:
  name=p.name.removesuffix('-call.json');v=read(p)
  assert sha(out/(name+'-request.json'))==v['request_sha256'] and sha(out/(name+'-response.json'))==v['response_sha256']
 labels=read(out/'scoring-labels.json');ld={l['id']:l for l in labels}
 review=read(out/'score-reviewed.json');assert review['review'].strip();matches=review['matches']
 assert len(matches)==len(labels) and {m['label_id'] for m in matches}==set(ld)
 for m in matches:assert (m['quote'].strip() and m['quote'] in report) if m['detected'] else m['quote']==''
 baseline={m['label_id']:m for m in read(out/'baseline-score-reviewed.json')['matches'] if m['arm']=='section'}
 stats={k:sum(m['detected'] and ld[m['label_id']]['kind']==k for m in matches) for k in ['true','false_positive']}
 stats.update({'session':out.name,'raw_findings':len(cs),'final_findings':len(rec['groups'])+len(rec['cross_issues']),'expected_units':sum(a['expected_units'] for a in audits),'checked_units':sum(a['checked_units'] for a in audits),'audit_errors':dict(collections.Counter(e['kind'] for a in audits for e in a['errors'])),'changes':[{'label_id':m['label_id'],'kind':ld[m['label_id']]['kind'],'baseline':baseline[m['label_id']]['detected'],'treatment':m['detected']} for m in matches if baseline[m['label_id']]['detected']!=m['detected']]})
 write(out/'validation-audit.json',audits);rows.append(stats)
assert len(rows)==10
keys=['true','false_positive','raw_findings','final_findings','expected_units','checked_units']
result={'verified_artifacts':True,'sessions':rows,'totals':{k:sum(r[k] for r in rows) for k in keys},'audit_errors':dict(sum([collections.Counter(r['audit_errors']) for r in rows],collections.Counter()))}
write(ROOT/'results.json',result);write(Path('experiments/consistency-wording/results.json'),result)
print(json.dumps(result,indent=2))
