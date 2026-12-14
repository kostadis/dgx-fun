"""Artifact and procedure-accounting audit; preserves model failures."""
import collections,json,sys,yaml
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'consistency-sectional'))
from run import read,write,sha
ROOT=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/storm-to-phandalin-clean-v1');manifest=read(ROOT/'manifest.json');rules=read(Path('experiments/storm-to-phandalin/rules.json'));rids={r['rule_id'] for r in rules}
assert sha(Path(manifest['target']))==manifest['target_sha256']==sha(ROOT/'target.md')
assert sha(Path('experiments/storm-to-phandalin/rules.json'))==manifest['rules_sha256']
for p,h in manifest['source_files'].items():assert sha(Path(p))==h
for p,v in read(Path('experiments/storm-to-phandalin/storm-provenance.json')).items():assert sha(Path(p))==v['sha256']
rows={};all_findings={}
for arm in ['baseline','transfer']:
 errors=[];findings=[];coverage=[];procedures=[]
 for p in sorted((ROOT/arm).glob('*-request.json')):
  name=p.name.removesuffix('-request.json');req=read(p);u=json.loads(req['user']);r=read(p.with_name(name+'-response.json'));receipt=read(p.with_name(name+'-call.json'))
  assert sha(p)==receipt['request_sha256'] and sha(p.with_name(name+'-response.json'))==receipt['response_sha256']
  other=json.loads(read(ROOT/('baseline' if arm=='transfer' else 'transfer')/p.name)['user']);assert {k:v for k,v in u.items() if k!='required_procedures'}=={k:v for k,v in other.items() if k!='required_procedures'}
  units={t['unit_id']:t['text'] for t in u['target_units']};ids=[c['unit_id'] for c in r['checks']]
  if sorted(ids)!=sorted(units):errors.append({'call':name,'kind':'unit_accounting','expected':sorted(units),'actual':ids})
  coverage+=ids
  if arm=='transfer':
   actual=[c['rule_id'] for c in r['procedure_checks']]
   if len(actual)!=len(rids) or set(actual)!=rids:errors.append({'call':name,'kind':'procedure_accounting'})
   procedures+=r['procedure_checks']
   for c in r['procedure_checks']:
    if not set(c['unit_ids'])<=set(units):errors.append({'call':name,'kind':'unknown_procedure_unit'})
  elif r['procedure_checks']:errors.append({'call':name,'kind':'unexpected_baseline_procedures'})
  ev={e['evidence_id']:e['text'] for e in u['evidence']}
  for i,f in enumerate(r['issues']):
   ident=f'{name}:{i+1}'
   if not f['target_quote'] or f['target_quote'] not in units.get(f['unit_id'],''):errors.append({'finding':ident,'kind':'inexact_target'})
   if not set(f['evidence_ids'])<=set(ev) or not f['evidence_quote'] or not any(f['evidence_quote'] in ev.get(j,'') for j in f['evidence_ids']):errors.append({'finding':ident,'kind':'inexact_evidence'})
   if arm=='transfer' and (not f['rule_ids'] or not set(f['rule_ids'])<=rids):errors.append({'finding':ident,'kind':'invalid_rule_link'})
   findings.append(dict(finding_id=ident,**f))
 sections=[]
 for f in findings:
  sections.append(f"## {f['finding_id']} — unit {f['unit_id']}\n\n**Issue:** {f['issue']}\n\n**Target:** {f['target_quote']}\n\n**Evidence:** {f['evidence_quote']}\n\n**Reason:** {f['reason']}\n\n**Suggested fix:** {f['suggested_fix']}\n\n**Rules:** {', '.join(f['rule_ids'])}")
 report='\n\n'.join(sections) or 'No findings.';(ROOT/(arm+'.md')).write_text(report);write(ROOT/(arm+'-findings.json'),findings)
 rows[arm]={'raw_findings':len(findings),'checked_units':len(set(coverage)),'expected_units':manifest['units'],'procedure_rows':len(procedures),'procedure_statuses':dict(collections.Counter(c['status'] for c in procedures)),'errors':errors}
 all_findings[arm]=findings
write(ROOT/'audit.json',rows);print(json.dumps(rows,indent=2))
