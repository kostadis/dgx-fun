"""Build an offline, initially blinded side-by-side view of all answers."""
import json,html
from pathlib import Path
root=Path(__file__).parent
cases=json.loads((root/'data/eval.json').read_text())
errata=json.loads((root/'data/evaluation-errata.json').read_text())
cases=[{**r,**{k:v for k,v in errata.get(r['id'],{}).items() if k in ['answer','requirements']}} for r in cases]
issues_path=root/'assessment/evaluation-postrun-issues.json'
issues=json.loads(issues_path.read_text()) if issues_path.exists() else {}
cases=[{**r,'review_note':issues.get(r['id'],'')} for r in cases]
(root/'assessment').mkdir(exist_ok=True)
mapping={'baseline':'V3','cpt':'V1','sft':'V4','cpt-sft':'V2'}
(root/'assessment/variant-map.json').write_text(json.dumps(mapping))
rows=[]
for arm in mapping:
 p=root/'results'/arm/'outputs.jsonl'
 if p.exists():
  for line in p.read_text().splitlines():
   r=json.loads(line);r['variant']=mapping[arm];rows.append(r)
payload=json.dumps(dict(cases=cases,outputs=rows,mapping=mapping),ensure_ascii=False).replace('<','\\u003c')
page=r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Six-campaign world learning</title>
<style>body{font:17px/1.5 system-ui,sans-serif;margin:2rem auto;padding:0 1rem;max-width:1400px;color:#17202a;background:#f5f5f2}h1{font-size:1.6rem}select{max-width:90vw}select,button{font:inherit;padding:.4rem;margin:.3rem}#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem}article{background:white;padding:1rem;border:1px solid #ccd2d4;border-radius:8px}p.answer,#reference{white-space:pre-wrap}.meta{font-size:.85rem;color:#52616b}details{margin:1rem 0}#question{font-weight:600}label{display:inline-block;margin:.3rem}</style>
<h1>Six-campaign world learning</h1><p>Read the answers with training methods hidden, then reveal the labels. Generated dialogue and proposed ideas are hypothetical and may contradict campaign canon. Creative references are illustrations, not uniquely correct answers.</p>
<label>Case <select id="case"></select></label><label><input type="checkbox" id="context"> Supporting material supplied</label><button id="reveal">Reveal training methods</button>
<p id="question"></p><details><summary>Reference material and expected answer</summary><p id="reference"></p></details><div id="cards"></div>
<script id="dataset" type="application/json">PAYLOAD</script><script>
const data=JSON.parse(document.getElementById('dataset').textContent);const choose=document.getElementById('case');let revealed=false;
for(const c of data.cases){const o=document.createElement('option');o.value=c.id;o.textContent=c.id+' · '+c.kind+' · '+c.prompt;choose.appendChild(o)}
const names={baseline:'Original model',cpt:'Campaign text only',sft:'Task examples only','cpt-sft':'Campaign text + task examples'};
function draw(){const c=data.cases.find(x=>x.id===choose.value);const ctx=document.getElementById('context').checked;document.getElementById('question').textContent=c.prompt;document.getElementById('reference').textContent=(c.review_note?'Post-run reference concern (original test retained): '+c.review_note+'\n\n':'')+(c.answer?'Reference / illustrative answer: '+c.answer+'\n\n':'Synthetic roleplay; no single canonical reply.\n\n')+c.evidence;const box=document.getElementById('cards');box.replaceChildren();for(const variant of ['V1','V2','V3','V4']){const r=data.outputs.find(x=>x.variant===variant&&x.id===c.id&&x.context===ctx);const a=document.createElement('article'),h=document.createElement('h2'),p=document.createElement('p'),m=document.createElement('p');h.textContent=variant+(revealed&&r?' — '+names[r.arm]:'');p.className='answer';p.textContent=r?(r.error?'Generation error: '+r.error:r.answer):'Output not available';m.className='meta';m.textContent=r?r.output_tokens+' output tokens · '+r.finish_reason+' · '+r.seconds.toFixed(2)+' seconds':'';a.append(h,p,m);box.appendChild(a)}}
choose.onchange=draw;document.getElementById('context').onchange=draw;document.getElementById('reveal').onclick=()=>{revealed=!revealed;document.getElementById('reveal').textContent=revealed?'Hide training methods':'Reveal training methods';draw()};draw();
</script></html>'''
(root/'review.html').write_text(page.replace('PAYLOAD',payload))
print('Review page:',len(cases),'cases,',len(rows),'outputs')
