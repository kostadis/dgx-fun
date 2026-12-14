"""Score four-arm reports using the frozen prior label panel, with exact quotes."""
import json,subprocess,time
from pathlib import Path
ROOT=Path('/tmp/consistency-precedence-v1');SOURCE=Path('/tmp/consistency-explicit-v1')
ARMS=['control','precedence','coverage','both']
fields={'arm':{'type':'string','enum':ARMS},'label_id':{'type':'string'},'detected':{'type':'boolean'},'quote':{'type':'string'},'explanation':{'type':'string'}}
SCHEMA={'type':'object','properties':{'matches':{'type':'array','items':{'type':'object','properties':fields,'required':list(fields),'additionalProperties':False}}},'required':['matches'],'additionalProperties':False}
def score(out):
 labels=json.loads((SOURCE/out.name/'scoring-labels.json').read_text())['labels'];reports={a:(out/(a+'.md')).read_text() for a in ARMS}
 req={'system':'Evaluate consistency reports against historical adjudicated labels. For EVERY arm and label return one match. A true label is detected only if the report actually flags that same error, not merely mentions it or says it is correct. A false_positive label is detected only if the report repeats that historically rejected challenge within its exact scope; unrelated concerns about the same subject do not count. Detected matches require a nonempty exact contiguous quote from that arm report; absent matches require empty quote. Be conservative. Detection is not remedy correctness. Unmatched findings remain unadjudicated, not automatically true or false. Keep explanations brief. JSON only.','user':json.dumps({'labels':labels,'reports':reports}),'schema':SCHEMA}
 (out/'scoring-labels.json').write_text(json.dumps(labels,indent=2));(out/'score-request.json').write_text(json.dumps(req))
 if not (out/'score-response.json').exists():
  with (out/'score.log').open('w') as log:subprocess.run(['/home/kostadis/.venvs/main/bin/python','experiments/consistency-agentic/model_step.py',str(out/'score-request.json'),str(out/'score-response.json')],stdout=log,stderr=subprocess.STDOUT,check=True)
 matches=json.loads((out/'score-response.json').read_text())['matches'];expected={(a,l['id']) for a in ARMS for l in labels}
 assert len(matches)==len(expected) and {(m['arm'],m['label_id']) for m in matches}==expected
 for m in matches:assert (m['quote'].strip() and m['quote'] in reports[m['arm']]) if m['detected'] else m['quote']==''
 (out/'score-verified.json').write_text(json.dumps({'exact_quotes':True,'matches':len(matches)}));print(out.name,'SCORED',len(matches),flush=True)
if __name__=='__main__':
 pending={p.name for p in SOURCE.iterdir() if (p/'complete.json').exists()};assert len(pending)==10
 started=time.time()
 while pending:
  ready=[ROOT/n for n in sorted(pending) if all((ROOT/n/(a+'-done.json')).exists() for a in ARMS)]
  for out in ready:
   if not (out/'score-verified.json').exists():score(out)
   pending.remove(out.name)
  if pending:
   assert time.time()-started<7200,'Some runs did not complete; inspect run log'
   time.sleep(10)
 print('ALL SCORING COMPLETE',flush=True)
