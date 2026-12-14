"""Continue from evaluation generation through critique and training-data preparation."""
import json,time,subprocess,sys,hashlib
from pathlib import Path
root=Path(__file__).parent;data=root/'data'
while not (data/'eval-freeze.json').exists():time.sleep(5)
from data_checks import compose_eval
original=data/'eval-candidates.json'
if not original.exists():
 original.write_bytes((data/'eval.json').read_bytes())
 (data/'eval-candidates-freeze.json').write_bytes((data/'eval-freeze.json').read_bytes())
subprocess.run([sys.executable,str(root/'audit_data.py'),'eval'],check=True)
accepted=json.loads((data/'eval-audited.json').read_text());assert len(accepted)>=60
accepted=compose_eval(accepted,json.loads((data/'sentinels.json').read_text()))
sources=json.loads((data/'sources.json').read_text());sources.update(json.loads((data/'sentinel-sources.json').read_text()))
(data/'sources.json').write_text(json.dumps(sources,indent=2,ensure_ascii=False))
final=json.dumps(accepted,indent=2,ensure_ascii=False)
# A restart must not alter an evaluation after training candidate generation began.
if (data/'train-candidates.json').exists():assert (data/'eval.json').read_text()==final
else:
 temp=data/'eval.final.tmp';temp.write_text(final);temp.replace(data/'eval.json')
 (data/'eval-freeze.json').write_text(json.dumps(dict(sha256=hashlib.sha256((data/'eval.json').read_bytes()).hexdigest(),count=len(accepted),stage='audited before training examples'),indent=2))
print('FINAL_EVAL_FROZEN',len(accepted),flush=True)
subprocess.run([sys.executable,str(root/'generate_data.py'),'train'],check=True)
subprocess.run([sys.executable,str(root/'audit_data.py'),'train'],check=True)
(data/'train.json').write_bytes((data/'train-audited.json').read_bytes())
print('DATA_PIPELINE_COMPLETE',flush=True)
