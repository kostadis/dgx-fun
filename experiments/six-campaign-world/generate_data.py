"""Cached local-teacher generation, evaluation freeze first, exact evidence checks."""
import json,urllib.request,hashlib,time,sys,re,difflib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).parent;DATA=ROOT/'data';RAW=DATA/'teacher';RAW.mkdir(exist_ok=True)
bundles=json.loads((DATA/'bundles.json').read_text());sources=json.loads((DATA/'sources.json').read_text())
mode=sys.argv[1];assert mode in ['eval','train']
if mode=='train':assert (DATA/'eval-freeze.json').exists()
def payload_for(prompt,seed):
 return dict(model='qwen4-35b-a3b-basalt',messages=[{'role':'user','content':prompt}],temperature=.3,max_tokens=10000,seed=seed,chat_template_kwargs={'enable_thinking':False},response_format={'type':'json_object'})
def cached_file(name,prompt,seed):
 payload=payload_for(prompt,seed)
 return RAW/(name+'-'+hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()[:16]+'.json')
def call(name,prompt,seed):
 payload=payload_for(prompt,seed)
 name=cached_file(name,prompt,seed).stem
 f=RAW/(name+'.json')
 if f.exists():return json.loads(f.read_text())
 (RAW/(name+'-request.json')).write_text(json.dumps(payload))
 req=urllib.request.Request('http://192.168.1.147:8001/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
 j=json.load(urllib.request.urlopen(req,timeout=1200));(RAW/(name+'-raw.json')).write_text(json.dumps(j))
 assert j['choices'][0]['finish_reason']=='stop'
 obj=json.loads(j['choices'][0]['message']['content']);f.write_text(json.dumps(obj,indent=2));return obj
from data_checks import align_quote,remove_near_duplicates,available_slot
rows=[];rejected=[]
for i,b in enumerate(bundles):
 count=2 if mode=='eval' else 12
 kinds=[b['eval_kind']]*2 if mode=='eval' else ['fact']*6+['boundary']*2+['roleplay']*2+['hypothesis']*2
 exclusion=''
 prompt=f'''Create {count} source-grounded {mode} examples for a small campaign-world model. Return JSON {{"examples":[...]}} in this exact kind order: {json.dumps(kinds)}.
Every example fields: kind, prompt, answer, source, evidence, epistemic_status, actor, timeline, requirements (list of 2-4 concrete correctness constraints).
Campaign: {b['campaign']}. Primary actor for roleplay: {b['actor']} (use actual canonical spelling shown in source).
source must be ONE exact source ID below. evidence must be an EXACT CONTIGUOUS QUOTE from that source, between 30 and 220 words, sufficient to support the answer and requirements. Do not change punctuation or whitespace within quote. Use different facts/passages across examples; preferably spread across provided sources. Answers max 75 words; prompts max 90 words. Include character name and campaign-specific setting; no ambiguous pronouns.
Kinds: fact=answer source-supported question (including relationships/chronology); boundary=explicitly distinguish history, report, GM secret, future plan, or NPC knowledge; roleplay=invent a new situation and answer only as character dialogue (1-3 sentences); hypothesis=propose a NEW possible reaction or consequence as GM, explicitly labeled hypothetical, with a source-grounded rationale. For roleplay/hypothesis, answer is a synthetic illustration, NEVER a historical quotation. For fact/boundary, do not invent. If source does not establish something, admit uncertainty. Unknown is not license to ignore provided facts.
For boundary prompts, explicitly specify viewpoint and what information is available to that viewpoint if needed, without revealing the correct answer. Requirements must be grounded in evidence; never invent an NPC secret or assert all GM notes are known by an NPC. Character dialogue may not reveal future events or secrets the scene doesn't establish they know. Timeline should be a source-supported chapter or 'hypothetical scene using stated knowledge boundary'; do not invent chapter numbers. Actor is blank for fact questions unless applicable.
epistemic_status must be one of played_event, established_fact, reported_belief, gm_secret, future_plan, hypothetical, unknown_or_mixed. Use hypothetical for new dialogues/ideas; label factual plan questions future_plan, not played_event. Do not convert module possibilities or alternative strategy drafts into events.
For roleplay, invent a NEW remark or decision situation, not a replay of the historical scene. The answer MUST contain ONLY first-person spoken words: no stage directions, no name labels, no third-person actions, no quotation from source. For hypothesis, begin answer with "Hypothetically,". A named character may know only what the source and scene explicitly establish; inference is not certainty. Do not imitate dialogue already in the source. Avoid generic repeated catchphrases. Keep the answer short and natural. No fabricated references. Requirements must permit equivalent valid answers, not demand exact wording. {exclusion}
SOURCE EXCERPTS (source labels are coarse; read wording for actual epistemic status):\n'''+json.dumps(b['sources'],ensure_ascii=False)
 accepted_by_index={}
 for attempt in range(5):
  if len(accepted_by_index)==count:break
  try:
   name=f'{mode}-{b["id"]}-{attempt}';seed=604+i+attempt*1000
   indices=list(range(count));request_prompt=prompt
   if attempt and not cached_file(name,prompt,seed).exists():
    indices=[n for n in range(count) if n not in accepted_by_index]
    request_prompt=prompt.replace(f'Create {count} ',f'Create {len(indices)} ',1).replace(json.dumps(kinds),json.dumps([kinds[n] for n in indices]),1)
   obj=call(name,request_prompt,seed)
   candidates=obj['examples'];assert isinstance(candidates,list)
   for r in candidates:
    if any(r.get('prompt')==a['prompt'] for a in accepted_by_index.values()):continue
    n=available_slot(r.get('kind'),kinds,accepted_by_index)
    if n is None:continue
    try:
     assert r['kind']==kinds[n], 'kind'
     assert r['source'] in [x['source'] for x in b['sources']], 'source id'
     r['proposed_evidence']=r['evidence']
     r['evidence']=align_quote(r['evidence'],sources[r['source']]['text'])
     assert r['evidence'] in sources[r['source']]['text'], 'not exact source span'
     assert 8<=len(r['evidence'].split())<=260, 'evidence length'
     assert r['answer'].strip() and isinstance(r['requirements'],list) and len(r['requirements'])>=2
     assert r['epistemic_status'] in ['played_event','established_fact','reported_belief','gm_secret','future_plan','hypothetical','unknown_or_mixed']
     if r['kind'] in ['roleplay','hypothesis']:assert r['epistemic_status']=='hypothetical'
     r.update(id=f'{mode}-{b["id"]}-{n:02}',campaign=b['campaign'],bundle=b['id'],synthetic=r['kind'] in ['roleplay','hypothesis'])
     accepted_by_index[n]=r
    except Exception as e:rejected.append(dict(bundle=b['id'],attempt=attempt,index=n,error=repr(e)))
  except Exception as e:
   rejected.append(dict(bundle=b['id'],attempt=attempt,error=repr(e)))
  if len(accepted_by_index)<count:print('retry',mode,b['id'],attempt,'accepted',len(accepted_by_index),flush=True)
 accepted=[accepted_by_index[n] for n in sorted(accepted_by_index)]
 if len(accepted)<count:print('SHORTFALL',b['id'],count-len(accepted),flush=True)
 rows+=accepted
 (DATA/(mode+'-progress.json')).write_text(json.dumps(rows,indent=2,ensure_ascii=False))
 print(mode,b['id'],len(rows),flush=True)
unique=[];seen_prompts=set()
for r in rows:
 key=r['prompt'].strip().casefold()
 if key in seen_prompts:rejected.append(dict(id=r['id'],error='duplicate prompt'));continue
 seen_prompts.add(key);unique.append(r)
rows=unique
rows,near_duplicates=remove_near_duplicates(rows,json.loads((DATA/'eval.json').read_text()) if mode=='train' else [])
(DATA/(mode+'-near-duplicates.json')).write_text(json.dumps(near_duplicates,indent=2))
name='eval.json' if mode=='eval' else 'train-candidates.json'
(DATA/name).write_text(json.dumps(rows,indent=2,ensure_ascii=False));(DATA/(mode+'-rejections.json')).write_text(json.dumps(rejected,indent=2))
if mode=='eval':(DATA/'eval-freeze.json').write_text(json.dumps(dict(sha256=hashlib.sha256((DATA/name).read_bytes()).hexdigest(),count=len(rows)),indent=2))
print('COMPLETE',mode,len(rows),Counter(r['kind'] for r in rows),flush=True)
