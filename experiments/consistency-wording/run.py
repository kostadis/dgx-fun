"""Experimental replay changing only the checker instruction; frozen retrieval."""
import concurrent.futures,json,sys,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'consistency-sectional'))
import run as base
from audit import audit
ROOT=Path('/tmp/consistency-wording-v1')
SOURCE=Path('/tmp/consistency-sectional-v1')
def prepare():
 detailed=base.read(Path('experiments/hall-of-stone/requests/paragraph_mixed_detailed-1.json'))['system']
 manifest=[]
 for src in sorted(p.parent for p in SOURCE.glob('*/complete.json')):
  out=ROOT/src.name;out.mkdir(parents=True,exist_ok=True)
  for n in ['target.md','units.json','sources.json','records.json','packets.json','score-reviewed.json','scoring-labels.json','section.md']:
   dest=out/('baseline-'+n if n in ['score-reviewed.json','section.md'] else n)
   if dest.exists():assert dest.read_bytes()==(src/n).read_bytes()
   else:shutil.copy2(src/n,dest)
  for old in sorted(src.glob('local-*-request.json')):
   req=base.read(old);assert detailed.startswith(req['system'])
   req['system']=detailed;new=out/old.name
   if new.exists():assert base.read(new)==req
   else:base.write(new,req)
   manifest.append({'session':src.name,'name':old.stem,'baseline_sha256':base.sha(old),'treatment_sha256':base.sha(new)})
 assert len(manifest)==101
 base.write(ROOT/'manifest.json',manifest)
def execute(out):
 if (out/'complete.json').exists():return
 responses=[]
 for p in sorted(out.glob('local-*-request.json')):
  name=p.name.removesuffix('-request.json');req=base.read(p)
  r=base.call(out,name,req);base.write(out/(name+'-audit.json'),audit(r,json.loads(req['user'])));responses.append(r)
  print(out.name,name,'complete',flush=True)
 base.finish_arm(out,'section',responses)
 base.write(out/'complete.json',{'report_sha256':base.sha(out/'section.md'),'chunks':len(responses)})
 print(out.name,'COMPLETE',flush=True)
if __name__=='__main__':
 prepare()
 if '--prepare-only' not in sys.argv:
  failures=[]
  with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
   fs=[pool.submit(execute,p.parent) for p in ROOT.glob('*/target.md')]
   for f in concurrent.futures.as_completed(fs):
    try:f.result()
    except Exception as e:failures.append(repr(e));print('FAILED',repr(e),flush=True)
  assert not failures,failures
  print('ALL COMPLETE',flush=True)
