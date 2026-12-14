"""CPU-only check of every final SFT encoding before gradient updates."""
import json,collections
import run
rows=[]
for r in run.train:
 for context in (False,True):
  x,y=run.encode_sft(r,context)
  target=y[y!=-100].tolist()
  assert run.tok.decode(target,skip_special_tokens=True)==r['answer'],r['id']
  rows.append(dict(id=r['id'],kind=r['kind'],context=context,input_tokens=len(x),answer_tokens=len(target)))
report=dict(examples=len(rows),max_input_tokens=max(r['input_tokens'] for r in rows),input_tokens_per_epoch=sum(r['input_tokens'] for r in rows),answer_tokens_per_epoch=sum(r['answer_tokens'] for r in rows),all_decoded_answers_match=True,all_prefixes_masked=True)
(run.OUT/'mask-check-sft.json').write_text(json.dumps(report,indent=2));(run.OUT/'sft-token-accounting.json').write_text(json.dumps(rows,indent=2));print(json.dumps(report,indent=2))
