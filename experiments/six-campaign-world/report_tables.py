"""Summarize complete validated grading and report explicit reference exclusions."""
import json,statistics,collections
from pathlib import Path
p=Path(__file__).parent;a=p/'assessment';mapping=json.loads((a/'answer-map.json').read_text());scores={}
for f in a.glob('*.json'):
 if len(f.stem)==20:
  for s in json.loads(f.read_text())['scores']:
   assert s['sample_id'] not in scores;scores[s['sample_id']]=s
assert set(scores)==set(mapping) and len(scores)==888
issues=json.loads((a/'evaluation-postrun-issues.json').read_text());arms=['baseline','cpt','sft','cpt-sft'];labels={'baseline':'Baseline','cpt':'CPT','sft':'SFT','cpt-sft':'CPT+SFT'}
def rows(arm,kind,context,exclude=False):return [scores[k] for k,r in mapping.items() if r['arm']==arm and r['kind'] in kind and r['context']==context and (not exclude or r['id'] not in issues)]
def clean(rr):return sum(r['correctness']==2 and r['unsupported_claims']==0 and r['epistemic_error']==0 for r in rr)
def ratio(rr):return f'{clean(rr)}/{len(rr)}'
lines=['## Full local-model scoring','', 'All 888 answers have validated local-grader judgments. These are model-generated estimates, with the teacher/critic/grader overlap and reference-quality limitations described below. “Clean correct” means correctness=2 with neither unsupported-claim nor epistemic-error flags. Partial answers do not count as fully correct.','', '| Arm | Facts, no notes | Facts, notes | Boundaries, no notes | Boundaries, notes |','|---|---:|---:|---:|---:|']
for arm in arms:lines.append('| '+labels[arm]+' | '+' | '.join(ratio(rows(arm,[kind],ctx)) for kind in ['fact','boundary'] for ctx in [False,True])+' |')
lines += ['', 'Creative scores below are mean grounding / character fidelity, each on a 0–2 rubric. They measure source consistency and fit to the character; they are not a claim of originality or literary quality.','', '| Arm | Roleplay, no notes | Roleplay, notes | Hypotheses, no notes | Hypotheses, notes |','|---|---:|---:|---:|---:|']
for arm in arms:
 vals=[]
 for kind in ['roleplay','hypothesis']:
  for ctx in [False,True]:
   rr=rows(arm,[kind],ctx);vals.append(f"{statistics.mean(r['grounding'] for r in rr):.2f} / {statistics.mean(r['character_fidelity'] for r in rr):.2f}")
 lines.append('| '+labels[arm]+' | '+' | '.join(vals)+' |')
lines += ['', 'Sensitivity check excluding the four post-run reference concerns: factual-plus-boundary clean-correct counts below use 71 cases per condition (versus 73 in the full test). Creative scoring for the remaining 17 hypothesis cases is retained in the linked JSON. The exclusions do not repair every possible reference issue.','', '| Arm | No notes, full → excluded | Notes, full → excluded |','|---|---:|---:|']
sensitivity=[]
for arm in arms:
 vals=[]
 for ctx in [False,True]:
  rr=rows(arm,['fact','boundary'],ctx);ee=rows(arm,['fact','boundary'],ctx,True);vals.append(ratio(rr)+' → '+ratio(ee))
  hr=rows(arm,['hypothesis'],ctx,True);sensitivity.append(dict(arm=arm,context=ctx,full_n=len(rr),full_clean=clean(rr),excluded_n=len(ee),excluded_clean=clean(ee),remaining_hypotheses=len(hr),hypothesis_mean_grounding=statistics.mean(r['grounding'] for r in hr)))
 lines.append('| '+labels[arm]+' | '+' | '.join(vals)+' |')
lines += ['', 'Complete per-campaign, task and condition breakdowns: [summary](assessment/summary.json). Raw grades retain reasons, partial credit, knowledge-leakage and invented-history fields. [Sensitivity data](assessment/reference-sensitivity.json).','']
(a/'reference-sensitivity.json').write_text(json.dumps(sensitivity,indent=2));(a/'report-tables.md').write_text('\n'.join(lines));print('\n'.join(lines))
