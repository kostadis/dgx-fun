"""Retrospective ruling retrieval feasibility; not a consistency detection test."""
import os
os.environ['MEM0_TELEMETRY']='False'
import json,re,hashlib
from pathlib import Path
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from mem0 import Memory
root=Path('/home/kostadis/out-of-the-abyss/out-of-the-abyss/summaries');session='2026-11-09-chapter_76'
out=Path('/tmp/consistency-mem0-trial');out.mkdir(exist_ok=True)
records=[]
for p in sorted(root.glob('*/consistency*stage0*sources.yaml')):
 if p.parent.name[:10]>session[:10]:continue
 try:d=yaml.safe_load(p.read_text())
 except yaml.YAMLError:continue
 for i,x in enumerate((d.get('resolution') or {}).get('applied',[]) or []):
  if isinstance(x,dict):records.append({'id':hashlib.sha256((str(p)+str(i)).encode()).hexdigest(),'session':p.parent.name,'ruling':str(x.get('id',x.get('finding',i))),'text':yaml.safe_dump(x,allow_unicode=True),'source':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
retention=yaml.safe_load((root/session/'consistency_report_stage1_summary.sources.yaml').read_text())['verification']['stage0_retention'];cases=[]
for line in retention:
 match=re.match(r'(s0-\d+)(?:/[^:]+)?:\s*(.*)',line)
 if match:
  gold=[r['id'] for r in records if r['session']==session and r['ruling']==match[1]];assert len(gold)==1
  cases.append({'query':match[2],'gold':gold[0]})
assert len(cases)==14
m=Memory.from_config({'vector_store':{'provider':'qdrant','config':{'collection_name':'rulings','path':str(out/'qdrant'),'embedding_model_dims':1024}},'embedder':{'provider':'ollama','config':{'model':'qwen3-embedding:0.6b','ollama_base_url':'http://192.168.56.1:11434','embedding_dims':1024}},'llm':{'provider':'ollama','config':{'model':'unused','ollama_base_url':'http://192.168.56.1:11434'}},'history_db_path':str(out/'history.db')})
def forbidden(*a,**kw):raise RuntimeError('Unexpected inference')
m.llm.generate_response=forbidden
for i,r in enumerate(records):
 m.add(r['text'],user_id='consistency-trial',metadata={'record_id':r['id'],'session':r['session']},infer=False)
 if i%50==0:print('indexed',i,'of',len(records),flush=True)
v=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True);x=v.fit_transform([r['text'] for r in records])
for c in cases:
 sims=(x@v.transform([c['query']]).T).toarray().ravel()
 c['tfidf']=[records[i]['id'] for i in sorted(range(len(records)),key=lambda i:-sims[i])[:3]]
 c['mem0']=[h['metadata']['record_id'] for h in m.search(c['query'],filters={'user_id':'consistency-trial'},top_k=3,threshold=0)['results']]
report={'kind':'retrieval feasibility only','cases':len(cases),'memory_records':len(records),'sessions':len(set(r['session'] for r in records)),'metrics':{a:{'hits_at_1':sum(c['gold'] in c[a][:1] for c in cases),'hits_at_3':sum(c['gold'] in c[a] for c in cases)} for a in ['tfidf','mem0']},'all_same_session':{'hits':14,'records':sum(r['session']==session for r in records)},'limitations':['Queries are retrospective Stage 1 retention summaries containing correct outcomes; favorable retrieval test, not blinded error detection.','Session dates are not verified review timestamps; older rulings are distractors, not a historically reconstructed context.','No checker or summarizer was run; no error-detection or prevention claim is supported.']}
(out/'trace.json').write_text(json.dumps({'records':records,'cases':cases},indent=2));(out/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
