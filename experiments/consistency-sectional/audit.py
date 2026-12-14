"""Record model compliance failures without regenerating experimental outputs."""
from collections import Counter

def audit(response,payload):
 units={u['unit_id']:u for u in payload['target_units']}
 counts=Counter(c['unit_id'] for c in response['checks'])
 errors=[]
 missing=sorted(set(units)-set(counts))
 duplicate=sorted(i for i,n in counts.items() if n!=1)
 extra=sorted(set(counts)-set(units))
 if missing:errors.append({'kind':'missing_units','ids':missing})
 if duplicate:errors.append({'kind':'duplicate_units','ids':duplicate})
 if extra:errors.append({'kind':'extra_units','ids':extra})
 for c in response['checks']:
  if c['unit_id'] not in units:continue
  if not c['claim_summary'].strip():errors.append({'kind':'empty_summary','unit_id':c['unit_id']})
  if c['quote'] not in units[c['unit_id']]['text'] or (not c['quote'].strip() and c['status']!='nonfactual'):
   errors.append({'kind':'inexact_check_quote','unit_id':c['unit_id']})
 sources={s['source_id']:s['text'] for s in payload['sources']}
 memories={m['memory_id']:m['text'] for m in payload['memories']}
 context=[u['text'] for u in payload['target_units']+payload['neighbor_context_do_not_review']]
 for i,f in enumerate(response['issues']):
  if f['unit_id'] not in units or not f['target_quote'].strip() or f['target_quote'] not in units.get(f['unit_id'],{}).get('text',''):
   errors.append({'kind':'inexact_issue_target','candidate_index':i})
  if not set(f['source_ids'])<=set(sources) or not set(f['memory_ids'])<=set(memories):errors.append({'kind':'unknown_evidence_id','candidate_index':i})
  q=f['evidence_quote'];texts=[sources[j] for j in f['source_ids'] if j in sources]+[memories[j] for j in f['memory_ids'] if j in memories]+context
  if not q.strip() or not any(q in t for t in texts):errors.append({'kind':'inexact_issue_evidence','candidate_index':i})
 return {'expected_units':len(units),'checked_units':len(set(counts)&set(units)),'errors':errors}
