"""Create a fixed stratified, training-label-blinded subset for primary-agent review."""
import json,random
from pathlib import Path
p=Path(__file__).parent;cases=json.loads((p/'data/eval.json').read_text());chosen=[]
campaigns=sorted({r['campaign'] for r in cases if r['campaign']!='cross-campaign'})
for ci,campaign in enumerate(campaigns):
 for kinds in ([('fact',),('roleplay',)] if ci%2==0 else [('boundary',),('hypothesis',)]):
  found=next((r for r in cases if r['campaign']==campaign and r['kind'] in kinds),None)
  if found:chosen.append(found)
chosen+= [r for r in cases if r['bundle']=='agent-authored-sentinels']
chosen=list({r['id']:r for r in chosen}.values());rows=[]
errata=json.loads((p/'data/evaluation-errata.json').read_text())
chosen=[{**r,**{k:v for k,v in errata.get(r['id'],{}).items() if k in ['answer','requirements']}} for r in chosen]
for arm in ['baseline','cpt','sft','cpt-sft']:
 for l in (p/'results'/arm/'outputs.jsonl').read_text().splitlines():
  r=json.loads(l)
  selected=next((c for c in chosen if c['id']==r['id']),None)
  if selected and (selected['bundle']=='agent-authored-sentinels' or r['context']==bool(campaigns.index(selected['campaign'])%2)):rows.append(r)
random.Random(9481).shuffle(rows);mapping={f'blind-{i:03}':r for i,r in enumerate(rows)}
(p/'assessment/independent-map.json').write_text(json.dumps(mapping,indent=2))
review=[]
for c in chosen:
 review.append(dict(case=c,outputs=[dict(blind_id=k,answer=r['answer'],context=r['context'],finish_reason=r['finish_reason']) for k,r in mapping.items() if r['id']==c['id']]))
(p/'assessment/independent-review.json').write_text(json.dumps(review,indent=2,ensure_ascii=False));print(len(review),'cases',len(mapping),'answers')
