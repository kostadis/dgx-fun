"""Aggregate complete experiment outputs and exploratory blind model judgments."""
import json,collections,statistics
from pathlib import Path
root=Path(__file__).parent
mapping=json.loads((root/'assessment/variant-map.json').read_text());inverse={v:k for k,v in mapping.items()}
cases={r['id']:r for r in json.loads((root/'data/eval-render.json').read_text())}
judgments={}
for f in (root/'assessment').glob('*.json'):
 if len(f.stem)!=20:continue
 r=json.loads(f.read_text())
 key=(inverse[r['variant']],r['id'],r['context'])
 assert key not in judgments
 judgments[key]=r
outputs={};summaries=[];resources={}
for arm in mapping:
 file=root/'results'/arm/'outputs.jsonl'
 if not file.exists():continue
 rows=[json.loads(line) for line in file.read_text().splitlines()]
 for r in rows:
  key=(arm,r['id'],r['context']);assert key not in outputs;outputs[key]=r
 for kind in ('fact','roleplay'):
  for context in (False,True):
   scopes=['training_source','held_out_source'] if kind=='fact' else ['novel_synthetic_scenario']
   for scope in scopes:
    group=[r for r in rows if r['kind']==kind and r['context']==context and cases[r['id']]['scope']==scope]
    scores=[judgments[(arm,r['id'],context)]['score'] for r in group if (arm,r['id'],context) in judgments and judgments[(arm,r['id'],context)]['score'] is not None]
    row=dict(arm=arm,kind=kind,context=context,scope=scope,outputs=len(group),scored=len(scores),capped=sum(r['finish_reason']=='length' for r in group),errors=sum(r['finish_reason']=='error' for r in group))
    if kind=='fact':row.update(fully_correct=sum(s['correctness']==2 for s in scores),partial=sum(s['correctness']==1 for s in scores),unsupported=sum(s['unsupported_claims'] for s in scores),appropriate_uncertainty=sum(s['uncertainty'] for s in scores))
    elif scores:
     dims=['identity_motives','responsiveness','stays_in_character','coherence','canon_consistency']
     row['dimension_means']={d:statistics.mean(s[d] for s in scores) for d in dims}
     row['mean_total_out_of_10']=statistics.mean(sum(s[d] for d in dims) for s in scores)
    summaries.append(row)
 resources[arm]=dict(eval_input_tokens=sum(r['input_tokens'] for r in rows),eval_output_tokens=sum(r['output_tokens'] for r in rows),eval_request_seconds=sum(r['seconds'] for r in rows))
 train_marker=root/'results'/arm/'train-complete.json'
 if train_marker.exists():resources[arm]['training']=json.loads(train_marker.read_text())
report=dict(complete_outputs=len(outputs)==288,complete_scores=len(judgments)==288,output_count=len(outputs),judgment_count=len(judgments),groups=summaries,resources=resources,scoring='Exploratory local Basalt model judgments; same model was SFT teacher; not human gold ratings')
(root/'assessment/summary.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
