"""Count training and generation tokens without loading model weights."""
import json
from pathlib import Path
import run
r=run.ROOT/'results'
items=[]
for row in run.train:
 for context in (False,True):
  x,y=run.encode_sft(row,context)
  items.append(dict(id=row['id'],kind=row['kind'],context=context,input_tokens=len(x),supervised_tokens=int((y!=-100).sum())))
counts=json.loads((r/'corpus-token-counts.json').read_text())
counts['supervised_next_tokens']=counts['used_tokens']-counts['blocks']
report=dict(cpt=counts,sft_per_epoch=dict(examples=len(items),input_tokens=sum(x['input_tokens'] for x in items),supervised_tokens=sum(x['supervised_tokens'] for x in items)),sft_epochs=run.CONFIG['sft_epochs'],items=items)
(r/'training-token-accounting.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='items'},indent=2))
