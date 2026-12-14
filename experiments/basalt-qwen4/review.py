"""Three sequential full-document Spark replays with unchanged historical context."""
import json,time,hashlib,urllib.request,shutil,sys
from pathlib import Path
import dgxlib
THINKING=False
ROOT=Path('/tmp/phandalin-basalt-full-nothink-v1');ROOT.mkdir(exist_ok=True)
SOURCE=Path('/home/kostadis/data/decision-eval/phandalin-production-paragraph-v1/request.json')
BASE='http://192.168.1.147:8005';MODEL='qwen4-basalt-trial'
HEADERS={'Authorization':'Bearer '+Path('/tmp/basalt-trial-key').read_text().strip()}
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
original=json.loads(SOURCE.read_text());shutil.copy2(SOURCE,ROOT/'original-request.json')
target_source=Path('/home/kostadis/data/decision-eval/storm-to-phandalin-clean-v1/target.md')
assert sha(target_source)=='49e7ee740f1f51487e0e11774ffff7aafc07d5a39f0eab9903ac3454f3e965dc'
target=target_source.read_text();shutil.copy2(target_source,ROOT/'target.md')
separator='\n\n---\n\n## Document to Check\n\n'
assert original['user'].count(separator)==1
context,old_target=original['user'].split(separator)
assert len(old_target.split())==94
original['user']=context+separator+target
write(ROOT/'full-request.json',original)
shutil.copy2('experiments/basalt-qwen4/PROTOCOL.md',ROOT/'PROTOCOL.md')
cfg=dgxlib.resolve_model_config(MODEL,thinking=THINKING)
payload={'model':MODEL,'messages':[{'role':'system','content':original['system']},{'role':'user','content':original['user']}],'max_tokens':cfg.max_tokens,'stream':True,'stream_options':{'include_usage':True},**cfg.extra_body}
payload.update(temperature=0.7,top_p=0.8,top_k=20,min_p=0.0,presence_penalty=1.5,repetition_penalty=1.0)
prior=json.loads(Path('/home/kostadis/data/decision-eval/phandalin-spark-full-nothink-v1/payload.json').read_text())
assert payload['messages']==prior['messages'] and payload['max_tokens']==prior['max_tokens']
write(ROOT/'payload.json',payload)
models=json.loads(urllib.request.urlopen(urllib.request.Request(BASE+'/v1/models',headers=HEADERS),timeout=15).read());write(ROOT/'models.json',models)
assert any(m['id']==MODEL for m in models['data'])
for trial in range(1,4):
 out=ROOT/f'trial-{trial}';assert not out.exists();out.mkdir();start=time.monotonic();pieces=[];reasoning=[];usage=None;finish=None;first=None
 req=urllib.request.Request(BASE+'/v1/chat/completions',data=json.dumps(payload).encode(),headers={**HEADERS,'Content-Type':'application/json','Accept':'text/event-stream'})
 try:
  with urllib.request.urlopen(req,timeout=cfg.idle_timeout) as response, (out/'events.jsonl').open('w') as log:
   for raw in response:
    line=raw.decode().strip()
    if not line.startswith('data:'):continue
    data=line[5:].strip()
    if data=='[DONE]':break
    event=json.loads(data);log.write(json.dumps(event)+'\n');log.flush()
    if event.get('usage'):usage=event['usage']
    for choice in event.get('choices',[]):
     delta=choice.get('delta',{});content=delta.get('content') or '';think=delta.get('reasoning_content') or delta.get('reasoning') or ''
     if (content or think) and first is None:first=time.monotonic()-start
     pieces.append(content);reasoning.append(think)
     if choice.get('finish_reason'):finish=choice['finish_reason']
  (out/'response.md').write_text(''.join(pieces));(out/'reasoning.txt').write_text(''.join(reasoning))
  write(out/'receipt.json',{'seconds':time.monotonic()-start,'first_token_seconds':first,'finish_reason':finish,'usage':usage,'payload_sha256':sha(ROOT/'payload.json'),'original_request_sha256':sha(SOURCE),'response_sha256':sha(out/'response.md'),'reasoning_chars':sum(map(len,reasoning))})
  print('TRIAL',trial,'finish',finish,'seconds',round(time.monotonic()-start,1),'usage',usage,flush=True)
  assert finish=='stop' and ''.join(pieces).strip(),'Incomplete generation'
 except Exception as e:
  write(out/'error.json',{'error':repr(e),'elapsed_seconds':time.monotonic()-start});raise
