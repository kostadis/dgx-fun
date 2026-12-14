"""Deployment smoke checks; no campaign data or external tools are executed."""
import json,time,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent/'evidence';BASE='http://192.168.1.147:8005'
HEADERS={'Authorization':'Bearer '+Path('/tmp/basalt-trial-key').read_text().strip(),'Content-Type':'application/json'}
def save(name,data):(ROOT/(name+'.json')).write_text(json.dumps(data,indent=2))
def ask(name,**extra):
 payload={'model':'qwen4-basalt-trial','messages':[{'role':'user','content':'Return only the number: 17 + 25.'}],'temperature':0,'max_tokens':256,**extra}
 start=time.monotonic();req=urllib.request.Request(BASE+'/v1/chat/completions',data=json.dumps(payload).encode(),headers=HEADERS)
 result=json.loads(urllib.request.urlopen(req,timeout=180).read());save(name,{'request':payload,'response':result,'seconds':time.monotonic()-start});assert result['choices'][0]['finish_reason'] in ['stop','tool_calls'];return result
models=json.loads(urllib.request.urlopen(urllib.request.Request(BASE+'/v1/models',headers=HEADERS),timeout=10).read());save('models',models)
assert models['data'][0]['id']=='qwen4-basalt-trial' and models['data'][0]['meta']['n_ctx']==1048576
r=ask('default-off');assert r['choices'][0]['message']['content'].strip()=='42';assert not (r['choices'][0]['message'].get('reasoning') or r['choices'][0]['message'].get('reasoning_content'))
r=ask('thinking-on',max_tokens=2048,chat_template_kwargs={'enable_thinking':True,'reasoning_effort':'low'});assert '42' in r['choices'][0]['message']['content'];assert (r['choices'][0]['message'].get('reasoning_content') or r['choices'][0]['message'].get('reasoning'))
r=ask('json-schema',messages=[{'role':'user','content':'Return an object with answer equal to 42.'}],response_format={'type':'json_schema','json_schema':{'name':'answer','strict':True,'schema':{'type':'object','properties':{'answer':{'type':'integer'}},'required':['answer'],'additionalProperties':False}}});assert json.loads(r['choices'][0]['message']['content'])=={'answer':42}
tool={'type':'function','function':{'name':'get_weather','description':'Get weather for a city.','parameters':{'type':'object','properties':{'city':{'type':'string'}},'required':['city'],'additionalProperties':False}}}
r=ask('tool-call',messages=[{'role':'user','content':'Use get_weather for Paris.'}],tools=[tool],tool_choice={'type':'function','function':{'name':'get_weather'}});call=r['choices'][0]['message']['tool_calls'][0];assert call['function']['name']=='get_weather' and json.loads(call['function']['arguments'])['city']=='Paris'
print('PASS: model discovery, default no-thinking, thinking override, JSON schema, named tool call')
