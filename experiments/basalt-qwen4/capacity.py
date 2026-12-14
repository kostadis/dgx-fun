"""Near-native-limit capacity probe; synthetic retrieval is not review accuracy."""
import json,time,hashlib,urllib.request,random
from pathlib import Path
BASE='http://192.168.1.147:8005';MODEL='qwen4-basalt-trial'
HEADERS={'Authorization':'Bearer '+Path('/tmp/basalt-trial-key').read_text().strip()}
r=Path('/tmp/basalt-qwen4-capacity-v1');r.mkdir(exist_ok=False)
def write(name,x):(r/name).write_text(json.dumps(x,ensure_ascii=False,indent=2))
def post(route,data,timeout=1800):
 req=urllib.request.Request(BASE+route,data=json.dumps(data).encode(),headers={**HEADERS,'Content-Type':'application/json'})
 return json.loads(urllib.request.urlopen(req,timeout=timeout).read())
expected={'birch':'AZURE-6814','cedar':'COPPER-2973','maple':'IVORY-5408','oak':'VIOLET-1639','willow':'AMBER-8250'}
names=list(expected);fractions=[.02,.25,.5,.75,.98]
def messages(n):
 lines=[];positions={int(n*f):names[i] for i,f in enumerate(fractions)}
 for i in range(n):
  if i in positions:
   k=positions[i];lines.append(f'IMPORTANT RECORD: station {k} has access code {expected[k]}.')
  else:
   h=hashlib.sha256(f'capacity-row-{i}'.encode()).hexdigest()
   lines.append(f'Archive row {i}: batch {h[:16]}, parcel {h[16:32]}, checksum {h[32:48]}; this is background inventory.')
 return [{'role':'system','content':'Read the entire archive. Return only a JSON object mapping each requested station to its exact access code.'},{'role':'user','content':'\n'.join(lines)+'\n\nGive the access codes for birch, cedar, maple, oak and willow.'}]
n=12000;counts=[]
for attempt in range(5):
 msgs=messages(n);rendered=post('/apply-template',{'model':MODEL,'messages':msgs,'chat_template_kwargs':{'enable_thinking':False}})
 resp=post('/tokenize',{'model':MODEL,'content':rendered['prompt']})
 count=resp.get('count') or len(resp['tokens']);counts.append({'rows':n,'tokens':count})
 print('TOKENIZE',n,count,flush=True)
 if 1020000<=count<=1040000:break
 n=int(n*1030000/count)
else:raise RuntimeError('Could not prepare near-limit input')
assert count+1024<=1048576
payload={'model':MODEL,'messages':msgs,'max_tokens':1024,'temperature':0,'chat_template_kwargs':{'enable_thinking':False},'stream':True,'stream_options':{'include_usage':True}}
write('token-counts.json',counts);write('expected.json',expected);write('payload.json',payload)
req=urllib.request.Request(BASE+'/v1/chat/completions',data=json.dumps(payload).encode(),headers={**HEADERS,'Content-Type':'application/json','Accept':'text/event-stream'})
start=time.monotonic();parts=[];usage=None;finish=None;first=None
with urllib.request.urlopen(req,timeout=1800) as response,(r/'events.jsonl').open('w') as log:
 for raw in response:
  line=raw.decode().strip()
  if not line.startswith('data:'):continue
  data=line[5:].strip()
  if data=='[DONE]':break
  e=json.loads(data);log.write(json.dumps(e)+'\n');log.flush()
  if e.get('usage'):usage=e['usage']
  for c in e.get('choices',[]):
   chunk=c.get('delta',{}).get('content') or ''
   if chunk and first is None:first=time.monotonic()-start
   parts.append(chunk)
   if c.get('finish_reason'):finish=c['finish_reason']
text=''.join(parts);(r/'response.txt').write_text(text)
try:got=json.loads(text.strip().removeprefix('```json').removesuffix('```').strip())
except Exception:got={}
write('result.json',{'prompt_count_preflight':count,'seconds':time.monotonic()-start,'first_token_seconds':first,'finish_reason':finish,'usage':usage,'correct_facts':sum(got.get(k)==v for k,v in expected.items()),'total_facts':5,'returned':got,'payload_sha256':hashlib.sha256((r/'payload.json').read_bytes()).hexdigest()})
print((r/'result.json').read_text(),flush=True)
