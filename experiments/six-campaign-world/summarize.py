import json,statistics,collections
from pathlib import Path
root=Path(__file__).parent;dest=root/'assessment';mapping=json.loads((dest/'answer-map.json').read_text());scores={}
cases={r['id']:r for r in json.loads((root/'data/eval.json').read_text())}
for row in mapping.values():
 assert row['kind']==cases[row['id']]['kind']
 row['campaign']=cases[row['id']]['campaign']
for f in dest.glob('*.json'):
 if len(f.stem)!=20:continue
 for s in json.loads(f.read_text())['scores']:
  assert s['sample_id'] not in scores;scores[s['sample_id']]=s
report=[]
for arm in ['baseline','cpt','sft','cpt-sft']:
 for kind in ['fact','boundary','roleplay','hypothesis']:
  for context in [False,True]:
   for campaign in ['ALL']+sorted({r['campaign'] for r in mapping.values()}):
    keys=[k for k,r in mapping.items() if r['arm']==arm and r['kind']==kind and r['context']==context and (campaign=='ALL' or r['campaign']==campaign)]
    if not keys:continue
    graded=[scores[k] for k in keys if k in scores];row=dict(arm=arm,kind=kind,context=context,campaign=campaign,n=len(keys),scored=len(graded),capped=sum(mapping[k]['finish_reason']=='length' for k in keys),errors=sum(mapping[k]['finish_reason']=='error' for k in keys))
    if graded:
     dims=[k for k,v in graded[0].items() if type(v) is int]
     row['means']={d:statistics.mean(s[d] for s in graded) for d in dims}
     if kind in ['fact','boundary']:row['fully_correct']=sum(s['correctness']==2 for s in graded)
    report.append(row)
resources={}
for arm in ['baseline','cpt','sft','cpt-sft']:
 rows=[r for r in mapping.values() if r['arm']==arm];resources[arm]=dict(input_tokens=sum(r['input_tokens'] for r in rows),output_tokens=sum(r['output_tokens'] for r in rows),eval_seconds=sum(r['seconds'] for r in rows))
 f=root/'results'/arm/'train-complete.json'
 if f.exists():resources[arm]['training']=json.loads(f.read_text())
obj=dict(outputs=len(mapping),scored=len(scores),complete=len(scores)==len(mapping),groups=report,resources=resources,warning='Exploratory same local model used as teacher, critic and grader; one seed. Independent spot checks reported separately.')
(dest/'summary.json').write_text(json.dumps(obj,indent=2));print(json.dumps([r for r in report if r['campaign']=='ALL'],indent=2))
