import json,urllib.request,shutil,subprocess,sys
from pathlib import Path
root=Path('/tmp/dgx-campaign-training/experiments/six-campaign-world');p=root/'assessment';key='8aee79ccad920851b30a';raw=p/(key+'-raw.json');o=json.loads(raw.read_text());payload=o['request'];case_data=json.loads(payload['messages'][0]['content'].split('\n')[-2]);case=case_data['case'];ids=list(case_data['answers']);saved=p/'invalid-responses';saved.mkdir(exist_ok=True);shutil.copy2(raw,saved/raw.name)
dims={'correctness':2,'unsupported_claims':1,'epistemic_error':1} if case['kind'] in ['fact','boundary'] else {'responsiveness':2,'grounding':2,'character_fidelity':2,'coherence':2,'distinctness':2,'epistemic_error':1,'npc_knowledge_leak':1,'invented_history':1,'framing_error':1}
props={'sample_id':{'type':'string','enum':ids},'reason':{'type':'string'},**{k:{'type':'integer','minimum':0,'maximum':v} for k,v in dims.items()}}
payload['response_format']={'type':'json_schema','json_schema':{'name':'answer_scores','strict':True,'schema':{'type':'object','properties':{'scores':{'type':'array','minItems':8,'maxItems':8,'items':{'type':'object','properties':props,'required':list(props),'additionalProperties':False}}},'required':['scores'],'additionalProperties':False}}}
payload['messages'][0]['content']+='\nUse exactly one score for each of these eight IDs: '+json.dumps(ids)
req=urllib.request.Request('http://192.168.1.147:8001/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'});res=json.load(urllib.request.urlopen(req,timeout=1200));(p/(key+'-retry-raw.json')).write_text(json.dumps(dict(request=payload,response=res)));assert res['choices'][0]['finish_reason']=='stop';scores=json.loads(res['choices'][0]['message']['content'])['scores'];assert len(scores)==8 and {x['sample_id'] for x in scores}==set(ids)
for s in scores:
 for k,mx in dims.items():assert type(s[k]) is int and 0<=s[k]<=mx
(p/(key+'.json')).write_text(json.dumps(dict(case=case['id'],kind=case['kind'],scores=scores),indent=2));print('RETRY_SCORE_VALIDATED',flush=True)
with (root/'LEDGER.md').open('a') as f:f.write('\nGrading case eval-stormgiants-05-01 returned answer-0155 instead of requested answer-0195. Strict identity check stopped grading. Original response retained in assessment/invalid-responses; same rubric retried with constrained ID enum and explicit complete ID list. All eight IDs and score dimensions validated before resuming.\n')
subprocess.run([sys.executable,str(root/'score.py')],check=True)
for script in ['summarize.py','check_phrase_reuse.py','account_usage.py']:subprocess.run([sys.executable,str(root/script)],check=True)
print('AUTOMATED_ASSESSMENT_COMPLETE',flush=True)
