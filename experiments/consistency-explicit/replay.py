"""Replay explicit records with unchanged whole-document checkers; resumable receipts."""
import os
os.environ['MEM0_TELEMETRY']='False'
import json,re,subprocess,time,hashlib,shutil,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from mem0 import Memory
from sklearn.feature_extraction.text import TfidfVectorizer
ROOT=Path('/tmp/consistency-explicit-v1')
STEP='experiments/consistency-agentic/model_step.py'
MAIN='/home/kostadis/.venvs/main/bin/python'
MEM='/tmp/clef-mem0-venv/bin/python'
def run(cmd,log,env=None):
 with log.open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,env=env,check=True)
def session(out):
 src=Path(json.loads((out/'source.json').read_text())['directory'])
 command=json.loads((src/'baseline-command.json').read_text())
 target=Path(command[2]);before=hashlib.sha256(target.read_bytes()).hexdigest()
 data=json.loads((out/'retrieval.json').read_text());records=data['records']
 if 'selected' not in data:
  m=Memory.from_config({'vector_store':{'provider':'qdrant','config':{'collection_name':'rulings','path':str(out/'qdrant'),'embedding_model_dims':1024}},'embedder':{'provider':'ollama','config':{'model':'qwen3-embedding:0.6b','ollama_base_url':'http://192.168.56.1:11434','embedding_dims':1024}},'llm':{'provider':'ollama','config':{'model':'unused','ollama_base_url':'http://192.168.56.1:11434'}},'history_db_path':str(out/'memory.db')})
  for i,r in enumerate(records):m.add(r['text'],user_id='replay',metadata={'record_id':i},infer=False)
  old=json.loads((src/'retrieval.json').read_text());queries=[q['query'] for q in old['queries']]
  v=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True);x=v.fit_transform([r['text'] for r in records]);sets={'tfidf':set(),'mem0':set()};trace=[]
  for q in queries:
   scores=(x@v.transform([q]).T).toarray().ravel();lex=sorted(range(len(records)),key=lambda i:-scores[i])[:3]
   sem=[int(h['metadata']['record_id']) for h in m.search(q,filters={'user_id':'replay'},top_k=min(3,len(records)),threshold=0)['results']]
   sets['tfidf'].update(lex);sets['mem0'].update(sem);trace.append({'query':q,'tfidf':lex,'mem0':sem})
  data.update(queries=trace,selected={**{k:sorted(v) for k,v in sets.items()},'all_rulings':list(range(len(records)))})
  (out/'retrieval.json').write_text(json.dumps(data,indent=2));m.vector_store.client.close()
 print(out.name,'indexed',len(records),flush=True)
 for arm in ['tfidf','mem0','all_rulings']:
  if (out/(arm+'.done.json')).exists():continue
  memory=out/(arm+'-memory.md')
  # Preserve each historical arm's wrapper and command; replace only its memory content.
  oldmem=(src/(arm+'-memory.md')).read_text();oldrecords=json.loads((src/'retrieval.json').read_text())
  first=oldrecords['records'][oldrecords['selected'][arm][0]]['text']
  prefix=oldmem[:oldmem.index(first)]
  memory.write_text(prefix+'\n\n'.join(records[i]['text'] for i in data['selected'][arm]))
  a=json.loads((src/(arm+'-command.json')).read_text())
  oldpath=str(src/(arm+'-memory.md'));assert oldpath in a
  a[a.index(oldpath)]=str(memory);a[a.index('--output')+1]=str(out/(arm+'.md'))
  (out/(arm+'-command.json')).write_text(json.dumps(a,indent=2));start=time.time()
  run(a,out/(arm+'.log'))
  report=out/(arm+'.md');assert report.stat().st_size
  (out/(arm+'.done.json')).write_text(json.dumps({'seconds':time.time()-start,'sha256':hashlib.sha256(report.read_bytes()).hexdigest()}))
  print(out.name,arm,'complete',flush=True)
 # Capture unchanged baseline prompt, then reuse unchanged adaptive runner against explicit index.
 dest=out/'adaptive';dest.mkdir(exist_ok=True)
 env={**os.environ,'AGENTIC_OUTPUT':str(dest),'AGENTIC_SOURCE':str(src)}
 if not (dest/'input.json').exists():run([MAIN,STEP,'capture'],dest/'capture.log',env)
 if not (dest/'completion.json').exists():
  env.update(AGENTIC_SOURCE=str(out),AGENTIC_COLLECTION='rulings',AGENTIC_USER='replay')
  run([MEM,'experiments/consistency-agentic/run.py'],dest/'run.log',env)
 print(out.name,'adaptive complete',flush=True)
 # Existing 72-74 and 76 controls are reused; fill six missing original adaptive controls.
 existing=Path('/tmp/consistency-agentic') if out.name=='chapter_76' else Path('/tmp/consistency-agentic-three')/out.name
 if (existing/'completion.json').exists():
  (out/'original-adaptive.json').write_text(json.dumps({'directory':str(existing),'reused':True}))
 else:
  control=out/'original-adaptive';control.mkdir(exist_ok=True)
  shutil.copyfile(dest/'input.json',control/'input.json')
  env.update(AGENTIC_OUTPUT=str(control),AGENTIC_SOURCE=str(src),AGENTIC_COLLECTION='rulings',AGENTIC_USER='replay')
  if not (control/'completion.json').exists():run([MEM,'experiments/consistency-agentic/run.py'],control/'run.log',env)
  (out/'original-adaptive.json').write_text(json.dumps({'directory':str(control),'reused':False}))
 assert hashlib.sha256(target.read_bytes()).hexdigest()==before
 (out/'complete.json').write_text(json.dumps({'target_sha256':before,'finished':True}))
 print(out.name,'ALL COMPLETE',flush=True)
if __name__=='__main__':
 dirs=sorted(p.parent for p in ROOT.glob('*/retrieval.json'))
 if len(sys.argv)>1: dirs=[p for p in dirs if p.name in sys.argv[1:]]
 else: assert len(dirs)==10
 assert all((p/'normalization-reviewed.json').exists() for p in dirs)
 with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(session,dirs))
