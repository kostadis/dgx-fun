"""Replay frozen medium requests with only backend reasoning changed to high."""
import concurrent.futures, hashlib, json, shutil, subprocess, sys, time
from pathlib import Path
SOURCE=Path('/home/kostadis/data/decision-eval/storm-to-phandalin-clean-v1')
ROOT=Path('/tmp/storm-to-phandalin-high-v1')
BACKEND=Path('experiments/storm-to-phandalin/model-high.py')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,indent=2))
def prepare():
 ROOT.mkdir(exist_ok=True)
 hashes=json.loads((SOURCE/'SHA256.json').read_text())
 for name in ['manifest.json','target.md','units.json','sources.json','scoring-labels.json','excluded-notes.json','scoring-provenance.json']:
  assert sha(SOURCE/name)==hashes[name]
  shutil.copy2(SOURCE/name,ROOT/name)
 for src in sorted(SOURCE.glob('*/chunk-*-request.json')):
  assert sha(src)==hashes[str(src.relative_to(SOURCE))]
  dst=ROOT/src.relative_to(SOURCE);dst.parent.mkdir(exist_ok=True)
  if dst.exists():assert sha(dst)==sha(src)
  else:shutil.copy2(src,dst)
 write(ROOT/'run-config.json',{'model':'gpt-6.1-sol','reasoning_effort':'high','comparison_reasoning_effort':'medium','frozen_source':str(SOURCE),'backend_sha256':sha(BACKEND),'request_count':14})
def call(p):
 stem=p.name.removesuffix('-request.json');response=p.with_name(stem+'-response.json')
 if response.exists():assert p.with_name(stem+'-call.json').exists();return
 start=time.time()
 with p.with_name(stem+'.log').open('w') as log:
  subprocess.run(['/home/kostadis/.venvs/main/bin/python',str(BACKEND),str(p),str(response)],stdout=log,stderr=subprocess.STDOUT,check=True)
 req=json.loads(p.read_text());r=json.loads(response.read_text())
 write(p.with_name(stem+'-call.json'),{'seconds':time.time()-start,'request_sha256':sha(p),'response_sha256':sha(response),'input_words':len(req['system'].split())+len(req['user'].split()),'model':'gpt-6.1-sol','reasoning_effort':'high'})
 print(p.parent.name,stem,'COMPLETE',len(r['issues']),flush=True)
if __name__=='__main__':
 prepare()
 if '--prepare-only' not in sys.argv:
  start=time.time();failures=[]
  with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
   futures=[pool.submit(call,p) for p in sorted(ROOT.glob('*/chunk-*-request.json'))]
   for f in concurrent.futures.as_completed(futures):
    try:f.result()
    except Exception as e:failures.append(repr(e));print('FAILED',repr(e),flush=True)
  write(ROOT/'execution.json',{'wall_seconds':time.time()-start,'failures':failures})
  assert not failures,failures
