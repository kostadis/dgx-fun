"""Four-arm historical checker replay; stop on any backend failure."""
import os
os.environ['MEM0_TELEMETRY']='False'
import json,re,subprocess,hashlib,time
from pathlib import Path
from mem0 import Memory
from sklearn.feature_extraction.text import TfidfVectorizer
base=Path('/tmp/consistency-full-replay');s=base/'out-of-the-abyss/summaries/2026-11-09-chapter_76'
text=(s/'session-summary.md').read_text()
assert hashlib.sha256(text.encode()).hexdigest()=='76960d9651a5f61cff9b387459a81eea1dc42821199d887cda6ba5e6f782719a'
records=[]
for name in ['adjudication_stage0.md','adjudication_enhance.md']:
 p=s/'staged_review'/name
 for i,block in enumerate(re.split(r'\n(?=##? |### )',p.read_text())):
  records.append({'id':str(len(records)),'source':name,'text':block})
# Target-only queries: no Stage 1 reports, adjudications or retention summaries.
queries=[q[:6000] for q in re.split(r'\n(?=##? )',text) if len(q.strip())>80]
m=Memory.from_config({'vector_store':{'provider':'qdrant','config':{'collection_name':'full_rulings','path':str(base/'qdrant'),'embedding_model_dims':1024}},'embedder':{'provider':'ollama','config':{'model':'qwen3-embedding:0.6b','ollama_base_url':'http://192.168.56.1:11434','embedding_dims':1024}},'llm':{'provider':'ollama','config':{'model':'unused','ollama_base_url':'http://192.168.56.1:11434'}},'history_db_path':str(base/'memory.db')})
if not (base/'indexed').exists():
 for r in records:m.add(r['text'],user_id='full-replay',metadata={'record_id':r['id']},infer=False)
 (base/'indexed').write_text('done')
v=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True);x=v.fit_transform([r['text'] for r in records]);selected={'tfidf':set(),'mem0':set()};trace=[]
for q in queries:
 sims=(x@v.transform([q]).T).toarray().ravel();lex=sorted(range(len(records)),key=lambda i:-sims[i])[:3]
 sem=[int(h['metadata']['record_id']) for h in m.search(q,filters={'user_id':'full-replay'},top_k=3,threshold=0)['results']]
 selected['tfidf'].update(lex);selected['mem0'].update(sem);trace.append({'query':q,'tfidf':lex,'mem0':sem})
selected['all_rulings']=set(range(len(records)))
for arm,ids in selected.items():
 (base/(arm+'-memory.md')).write_text('# Earlier Stage 0 and enhancement adjudications\n\nThese records predate this Stage 1 check. Preserve their scope; verify findings against the target.\n\n'+'\n\n'.join(records[i]['text'] for i in sorted(ids)))
(base/'retrieval.json').write_text(json.dumps({'records':records,'queries':trace,'selected':{k:sorted(v) for k,v in selected.items()}},indent=2))
command=json.loads((base/'baseline-command.json').read_text())
for arm in ['tfidf','mem0','all_rulings']:
 a=command.copy();idx=a.index('--output');a[idx:idx]=['--context',str(base/(arm+'-memory.md'))];a[a.index('--output')+1]=str(base/(arm+'.md'))
 (base/(arm+'-command.json')).write_text(json.dumps(a,indent=2))
 start=time.time()
 with (base/(arm+'.log')).open('w') as f:r=subprocess.run(a,stdout=f,stderr=subprocess.STDOUT)
 print(arm,'exit',r.returncode,'seconds',round(time.time()-start),flush=True)
 if r.returncode:raise SystemExit(r.returncode)
