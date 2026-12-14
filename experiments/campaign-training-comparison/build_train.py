"""Generate source-grounded training examples using the user's local Basalt teacher."""
import json,urllib.request,re,hashlib
from pathlib import Path
from checks import validate
root=Path(__file__).parent;data=root/'data';sources=json.loads((data/'sources.json').read_text());ev=json.loads((data/'eval.json').read_text())
assert hashlib.sha256((data/'eval.json').read_bytes()).hexdigest()==json.loads((data/'eval-freeze.json').read_text())['sha256']
rawdir=data/'teacher';rawdir.mkdir(exist_ok=True)
def generate(name,prompt,count):
 f=rawdir/(name+'.json')
 if f.exists():j=json.loads(f.read_text())
 else:
  payload=dict(model='qwen4-35b-a3b-basalt',messages=[{'role':'user','content':prompt}],temperature=0.2,max_tokens=9000,seed=604,chat_template_kwargs={'enable_thinking':False},response_format={'type':'json_object'})
  (rawdir/(name+'-request.json')).write_text(json.dumps(payload))
  req=urllib.request.Request('http://192.168.1.147:8001/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
  j=json.load(urllib.request.urlopen(req,timeout=1200));f.write_text(json.dumps(j,indent=2))
 assert j['choices'][0]['finish_reason']=='stop',j['choices'][0]['finish_reason']
 content=j['choices'][0]['message']['content'];return json.loads(content)['examples']
rows=[]
for name in ['aletra-sotorra','iymrith','falcon-the-hunter','tamsin']:
 src=f'Phandalin/npcs/{name}.md';text=sources[src]['text']
 prompt='''Create 18 DISTINCT factual question/answer training examples about the supplied campaign NPC record. Return JSON only: {"examples":[{"prompt":"...","answer":"...","evidence":"exact contiguous quote from source"}]}. Each question must identify the NPC and specify chapter/time where relevant. Answers should be concise and only assert supported facts. Include uncertainty and testimony versus established facts. No new facts. Evidence must exactly copy one sufficient passage from source (plain Unicode, preserve punctuation), maximum 200 words. Use varied questions on different facts; do not ask unanswerable questions unless the record explicitly marks uncertainty. Do not include citations in answer; provenance is in evidence. SOURCE:\n'''+text
 examples=generate(name,prompt,18)
 for ex in examples:
  rows.append(dict(id=f'train-fact-{len(rows)+1:03}',kind='fact',prompt=ex['prompt'],answer=ex['answer'],source=src,evidence=ex['evidence'],synthetic=True,campaign='Phandalin'))
 print(name,len(examples),flush=True)
persona=next(x['evidence'] for x in ev if x['kind']=='roleplay')
roleprompt='''Create 24 varied SHORT synthetic roleplay training examples for Aletra Sotorra. These are invented teaching examples, not historical quotations or new campaign canon. Setting: hypothetical conversations AFTER chapter 59 and BEFORE the warehouse confrontation. Use only the personality and background below. Do not refer to future events. Return JSON only: {"examples":[{"prompt":"a specific new interlocutor remark or situation","answer":"Aletra's first-person spoken response, 1-3 sentences, no narration or other speakers"}]}. Make scenarios diverse: bargaining over ordinary supplies, recruiting a worker, inspecting damaged goods, dealing with delays, praising competence, offering work to Valphine, family ambition, refusing charity, privacy, practical contingency planning. Express pragmatic self-interest, cold family ties, profit and restoration ambitions without caricature or invented historical claims. Do not reproduce source dialogue. BACKGROUND:\n'''+persona
for ex in generate('aletra-dialogue',roleprompt,24):
 rows.append(dict(id=f'train-role-{len(rows)+1:03}',kind='roleplay',prompt=ex['prompt'],answer=ex['answer'],source='Phandalin/npcs/aletra-sotorra.md',evidence=persona,synthetic=True,campaign='Phandalin',timeline=next(x['timeline'] for x in ev if x['kind']=='roleplay')))
# Exact evidence failures are retained in the rejected file, never silently repaired.
good=[];bad=[]
for r in rows:
 try:validate([r],ev,sources);good.append(r)
 except ValueError as err:bad.append(dict(row=r,error=str(err)))
(data/'train-candidates.json').write_text(json.dumps(good,ensure_ascii=False,indent=2))
(data/'train-rejected.json').write_text(json.dumps(bad,ensure_ascii=False,indent=2))
print('Candidates',len(good),'rejected',len(bad),flush=True)
