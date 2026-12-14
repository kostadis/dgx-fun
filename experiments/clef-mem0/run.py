"""Retrospective exact-decision memory replay; see README for fixed protocol."""
import os
os.environ['MEM0_TELEMETRY']='False'
import json,sys,time,hashlib,importlib.metadata
from pathlib import Path
sys.path[:0]=[str(Path(__file__).resolve().parents[2]/'clef/eval'),str(Path(__file__).resolve().parents[2]/'clef/finetune')]
import tasks as T
from clef_readout import evaluate
from sklearn.feature_extraction.text import TfidfVectorizer
from mem0 import Memory
ROOT=Path(os.environ.get('MEM0_TRIAL_DIR','/tmp/clef-mem0-trial'))
ROOT.mkdir(exist_ok=True)
SOURCE=Path('/home/kostadis/data/decision-eval/clef-card-training-v1')
train=json.loads((SOURCE/'development.json').read_text());test=json.loads((SOURCE/'holdout.json').read_text())
assert max(r['session'][:10] for r in train)<min(r['session'][:10] for r in test)
assert not ({r['record_id'] for r in train}&{r['record_id'] for r in test})
byid={r['record_id']:r for r in train}
texts=[r['features']['card_text'] for r in train]
v=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True);matrix=v.fit_transform(texts)
config={'vector_store':{'provider':'qdrant','config':{'collection_name':'clef_decisions','path':str(ROOT/'qdrant'),'embedding_model_dims':1024}},'embedder':{'provider':'ollama','config':{'model':'qwen3-embedding:0.6b','ollama_base_url':'http://192.168.56.1:11434','embedding_dims':1024}},'llm':{'provider':'ollama','config':{'model':'unused-infer-false','ollama_base_url':'http://192.168.56.1:11434'}},'history_db_path':str(ROOT/'history.db')}
m=Memory.from_config(config)
manifest={'mem0_version':importlib.metadata.version('mem0ai'),'config':config,'train_sha':hashlib.sha256((SOURCE/'development.json').read_bytes()).hexdigest(),'test_sha':hashlib.sha256((SOURCE/'holdout.json').read_bytes()).hexdigest(),'top_k':3,'arms':['baseline','tfidf','mem0'],'question':T.Q_E1_PROSE['accept']}
mp=ROOT/'manifest.json'
if mp.exists():assert json.loads(mp.read_text())==manifest
else:mp.write_text(json.dumps(manifest,indent=2))
# Fail closed if inference is ever invoked: this arm tests exact-record memory.
def forbidden(*a,**kw):raise RuntimeError('Unexpected LLM extraction')
m.llm.generate_response=forbidden
indexed=ROOT/'indexed.jsonl';done=set(indexed.read_text().splitlines()) if indexed.exists() else set()
for i,r in enumerate(train):
 if r['record_id'] not in done:
  m.add(r['features']['card_text'],user_id='campaign-review-trial',metadata={'record_id':r['record_id'],'session':r['session'],'verdict':r['target']['verdict']},infer=False)
  with indexed.open('a') as f:f.write(r['record_id']+'\n')
 if (i+1)%100==0:print('indexed',i+1,flush=True)
results_path=ROOT/'results.jsonl'
results=[json.loads(x) for x in results_path.read_text().splitlines()] if results_path.exists() else []
completed={(x['record_id'],x['arm']) for x in results}
for i,r in enumerate(test):
 text=r['features']['card_text']
 sims=(matrix@v.transform([text]).T).toarray().ravel()
 lexical=sorted(range(len(train)),key=lambda j:(-sims[j],train[j]['record_id']))[:3]
 hits=m.search(text,filters={'user_id':'campaign-review-trial'},top_k=3,threshold=0)['results']
 semantic=[byid[h['metadata']['record_id']] for h in hits]
 assert len(semantic)==3 and len({x['record_id'] for x in semantic})==3
 for arm,memories in [('baseline',[]),('tfidf',[train[j] for j in lexical]),('mem0',semantic)]:
  if (r['record_id'],arm) in completed:continue
  state=text
  if memories:
   state='Earlier decisions from this campaign are contextual evidence, not universal replacement rules. Judge only the CURRENT CARD.\n\n'+ '\n\n'.join('PAST CARD:\n'+h['features']['card_text']+'\nRECORDED GM VERDICT: '+h['target']['verdict'] for h in memories)+'\n\nCURRENT CARD:\n'+text
  start=time.monotonic()
  answer,model,usage=T.systemone('clef',state,{'accept':T.Q_E1_PROSE['accept']})
  out={'record_id':r['record_id'],'arm':arm,'p':answer['accept']['noul'],'model':model,'seconds':time.monotonic()-start,'memory_ids':[h['record_id'] for h in memories],'state':state,'usage':usage}
  assert model=='clef'
  with results_path.open('a') as f:f.write(json.dumps(out)+'\n')
  results.append(out)
 if (i+1)%10==0:print('scored',i+1,'/',len(test),flush=True)
lookup={(x['record_id'],x['arm']):x['p'] for x in results}
scores={a:[lookup[r['record_id'],a] for r in test] for a in manifest['arms']}
report={'protocol':manifest,'metrics':{a:evaluate(test,p) for a,p in scores.items()}}
base=report['metrics']['baseline']['groups'];coverage=base['over90']['cards']+base['80to90']['cards']
report['matched_coverage']={}
for arm,p in scores.items():
 ranked=sorted([j for j,r in enumerate(test) if r['concrete_proposal']],key=lambda j:(-p[j],test[j]['record_id']))
 selected=ranked[:coverage]
 report['matched_coverage'][arm]={'cards':coverage,'nonapprovals':sum(not test[j]['target']['approve_as_presented'] for j in selected),'boundary_score':p[selected[-1]],'ties_at_boundary':sum(p[j]==p[selected[-1]] for j in ranked)}
(ROOT/'report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report['metrics'],indent=2),flush=True)
