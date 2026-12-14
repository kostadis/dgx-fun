"""Ten-session four-arm retrospective replay. Outputs require adjudication."""
import os
os.environ['MEM0_TELEMETRY']='False'
import json,re,subprocess,time,hashlib
from pathlib import Path
import yaml
from mem0 import Memory
from sklearn.feature_extraction.text import TfidfVectorizer
base=Path('/tmp/consistency-ten');rows=json.load(open(base/'selection.json'));assert len(rows)==10
for row in rows:
 assert row['preflight']=={'missing_context':[],'config':True,'registry':True,'misplaced_config':False},row['session']
for row in rows:
 dest=Path(row['directory']);camp=dest/'out-of-the-abyss';target=Path(row['target']);text=target.read_text();records=[]
 for name in row['memory']:
  p=dest/name
  if p.suffix=='.yaml':
   raw=yaml.safe_load(p.read_text());raw=raw.get('consistency_check',raw)
   for key in ['resolution','rulings','adjudication','vtt_adjudicated','carry_forward']:
    if raw.get(key):
     value=raw[key]
     groups=value.items() if isinstance(value,dict) else [(key,value)]
     for label,items in groups:
      for item in (items if isinstance(items,list) else [items]):
       rendered=yaml.safe_dump(item,allow_unicode=True,sort_keys=False)
       if len(rendered.strip())>20:records.append({'source':name,'text':key+'/'+str(label)+':\n'+rendered})
  else:
   records.extend({'source':name,'text':b} for b in re.split(r'\n(?=##? |### )',p.read_text()))
 if not records:
  (dest/'excluded.json').write_text(json.dumps({'reason':'No adjudicated Stage 0 records in selected manifest; snapshot also contains Stage 1 decisions, so reconstruct provenance before inclusion.'}))
  print(row['session'],'EXCLUDED pending provenance reconstruction',flush=True)
  continue
 queries=[q[:6000] for q in re.split(r'\n(?=##? )',text) if len(q.strip())>80]
 tracepath=dest/'retrieval.json'
 if tracepath.exists():saved=json.loads(tracepath.read_text());selected=saved['selected']
 else:
  m=Memory.from_config({'vector_store':{'provider':'qdrant','config':{'collection_name':'rulings','path':str(dest/'qdrant'),'embedding_model_dims':1024}},'embedder':{'provider':'ollama','config':{'model':'qwen3-embedding:0.6b','ollama_base_url':'http://192.168.56.1:11434','embedding_dims':1024}},'llm':{'provider':'ollama','config':{'model':'unused','ollama_base_url':'http://192.168.56.1:11434'}},'history_db_path':str(dest/'memory.db')})
  for i,r in enumerate(records):m.add(r['text'],user_id='replay',metadata={'record_id':i},infer=False)
  v=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True);x=v.fit_transform([r['text'] for r in records]);sets={'tfidf':set(),'mem0':set()};trace=[]
  for q in queries:
   sims=(x@v.transform([q]).T).toarray().ravel();lex=sorted(range(len(records)),key=lambda i:-sims[i])[:3]
   sem=[int(h['metadata']['record_id']) for h in m.search(q,filters={'user_id':'replay'},top_k=min(3,len(records)),threshold=0)['results']]
   sets['tfidf'].update(lex);sets['mem0'].update(sem);trace.append({'query':q,'tfidf':lex,'mem0':sem})
  selected={k:sorted(v) for k,v in sets.items()};selected['all_rulings']=list(range(len(records)))
  tracepath.write_text(json.dumps({'records':records,'queries':trace,'selected':selected},indent=2));m.vector_store.client.close()
 for arm in ['baseline','tfidf','mem0','all_rulings']:
  if (dest/(arm+'.done.json')).exists():continue
  context=row['context'].copy()
  if arm!='baseline':
   p=dest/(arm+'-memory.md');p.write_text('# Prior Stage 0 rulings\n\nPreserve their scope and verify against the target.\n\n'+'\n\n'.join(records[i]['text'] for i in selected[arm]));context.append(str(p))
  a=['/home/kostadis/.venvs/main/bin/python','/home/kostadis/src/CampaignGenerator/session_doc/check_consistency.py',str(target),'--config',str(camp/'config/config.yaml'),'--backend','codex-cli','--model','gpt-6.1-sol','--codex-reasoning-effort','medium','--context',*context,'--output',str(dest/(arm+'.md'))]
  (dest/(arm+'-command.json')).write_text(json.dumps(a,indent=2));start=time.time()
  with (dest/(arm+'.log')).open('w') as f:r=subprocess.run(a,stdout=f,stderr=subprocess.STDOUT)
  print(row['session'],arm,'exit',r.returncode,flush=True)
  if r.returncode:raise SystemExit(r.returncode)
  assert (dest/(arm+'.md')).stat().st_size>0
  (dest/(arm+'.done.json')).write_text(json.dumps({'exit':0,'seconds':time.time()-start,'sha256':hashlib.sha256((dest/(arm+'.md')).read_bytes()).hexdigest()}))
print('BATCH EXIT; inspect completion receipts and exclusions before reporting totals',flush=True)
