"""Retrieve frozen historical production evidence through Mem0, without LLM extraction."""
import os
os.environ['MEM0_TELEMETRY']='False'
import json,re,hashlib,sys,time
from pathlib import Path
ROOT=Path('/tmp/phandalin-mem0-paragraph-v1');ROOT.mkdir(exist_ok=True)
SOURCE=Path('/home/kostadis/data/decision-eval/phandalin-production-paragraph-v1')
def write(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare():
 from campaignlib import canonical_context_section
 original=json.loads((SOURCE/'request.json').read_text());prov=json.loads((SOURCE/'provenance.json').read_text());hist=SOURCE/'historical-campaign'
 sections=[('docs/entity_registry.yaml',canonical_context_section(hist))]
 for label,name in [('campaign_state','docs/campaign_state.md'),('world_state','docs/world_state.md')]+[(Path(c['path']).name,c['path']) for c in prov['original_invocation']['context']]:sections.append((name,f"## {label}\n\n{(hist/name).read_text().strip()}"))
 context='## Campaign Context\n\n'+'\n\n---\n\n'.join(text for _,text in sections)
 target=(SOURCE/'target.md').read_text();assert original['user']==context+'\n\n---\n\n## Document to Check\n\n'+target
 records=[]
 for path,text in sections:
  words=list(re.finditer(r'\S+',text));header=text.split('\n',1)[0]
  for start in range(0,len(words),500):
   end=min(start+600,len(words));lo=words[start].start();hi=words[end-1].end();piece=text[lo:hi]
   records.append({'record_id':len(records),'source':path,'header':header,'start':lo,'end':hi,'text':piece,'memory':f'Source: {path}\n{header}\n\n{piece}'})
   if end==len(words):break
 queries=[{'query_id':'paragraph','text':target,'top_k':12}]+[{'query_id':f'sentence-{i+1}','text':s,'top_k':3} for i,s in enumerate(re.split(r'(?<=[.!?])\s+',target)) if s.strip()]
 write(ROOT/'records.json',records);write(ROOT/'queries.json',queries);write(ROOT/'original-request.json',original)
 write(ROOT/'protocol.json',{'source':str(SOURCE),'source_request_sha256':sha(SOURCE/'request.json'),'records':len(records),'chunk_words':600,'overlap_words':100,'selection':'union paragraph top12 and each sentence top3, source order','infer':False,'embedding_model':'qwen3-embedding:0.6b','embedding_endpoint':'http://192.168.56.1:11434','target_words':len(target.split()),'source_context_words':len(context.split())})
 print('PREPARED',len(records),'records',len(queries),'queries',flush=True)
def retrieve():
 from mem0 import Memory
 start=time.monotonic();records=json.loads((ROOT/'records.json').read_text());queries=json.loads((ROOT/'queries.json').read_text())
 assert not (ROOT/'qdrant').exists(),'Do not overwrite an existing index'
 m=Memory.from_config({'vector_store':{'provider':'qdrant','config':{'collection_name':'historical_production','path':str(ROOT/'qdrant'),'embedding_model_dims':1024}},'embedder':{'provider':'ollama','config':{'model':'qwen3-embedding:0.6b','ollama_base_url':'http://192.168.56.1:11434','embedding_dims':1024}},'llm':{'provider':'ollama','config':{'model':'unused','ollama_base_url':'http://192.168.56.1:11434'}},'history_db_path':str(ROOT/'memory.db')})
 adds=[]
 for i,r in enumerate(records):
  adds.append(m.add(r['memory'],user_id='paragraph-replay',metadata={'record_id':r['record_id'],'source':r['source']},infer=False))
  if (i+1)%20==0:print('INDEXED',i+1,flush=True)
 write(ROOT/'add-receipts.json',adds)
 allrows=m.get_all(filters={'user_id':'paragraph-replay'},top_k=len(records)+1)['results'];assert len(allrows)==len(records)
 for row in allrows:assert row['memory']==records[int(row['metadata']['record_id'])]['memory']
 write(ROOT/'enumeration.json',allrows);indexed=time.monotonic();hits=[];ids=set()
 for q in queries:
  result=m.search(q['text'],filters={'user_id':'paragraph-replay'},top_k=q['top_k'],threshold=0)['results']
  for h in result:
   rid=int(h['metadata']['record_id']);assert h['memory']==records[rid]['memory'];ids.add(rid)
  hits.append({'query':q,'results':result})
 write(ROOT/'search-results.json',hits);m.vector_store.client.close()
 original=json.loads((ROOT/'original-request.json').read_text());target=queries[0]['text']
 context='## Campaign Context\n\n'+'\n\n---\n\n'.join(records[i]['memory'] for i in sorted(ids))
 req={'system':original['system'],'user':context+'\n\n---\n\n## Document to Check\n\n'+target};write(ROOT/'request.json',req)
 write(ROOT/'retrieval.json',{'selected_ids':sorted(ids),'selected_count':len(ids),'context_words':len(context.split()),'index_seconds':indexed-start,'search_seconds':time.monotonic()-indexed,'request_sha256':sha(ROOT/'request.json')})
 print('RETRIEVED',len(ids),'records',len(context.split()),'context words',flush=True)
if __name__=='__main__':
 if '--prepare' in sys.argv:prepare()
 else:retrieve()
