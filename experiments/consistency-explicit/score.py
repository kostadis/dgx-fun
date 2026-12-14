"""Evidence-linked retrospective scoring; never passed to normalization/checkers."""
import json,re,subprocess,sys
from pathlib import Path
import yaml
ROOT=Path('/tmp/consistency-explicit-v1');CAMPAIGN=Path('/home/kostadis/out-of-the-abyss/out-of-the-abyss/summaries')
fields={'arm':{'type':'string'},'label_id':{'type':'string'},'detected':{'type':'boolean'},'quote':{'type':'string'},'explanation':{'type':'string'}}
schema={'type':'object','properties':{'matches':{'type':'array','items':{'type':'object','properties':fields,'required':list(fields),'additionalProperties':False}}},'required':['matches'],'additionalProperties':False}
def labels(chapter,session):
 manifest=next(session.glob('*stage1*.sources.yaml'));raw=yaml.safe_load(manifest.read_text());raw=raw.get('consistency_check',raw);res=raw['resolution'];out=[]
 def add(kind,desc):out.append({'id':f'{kind}-{len(out)}','kind':kind,'description':desc})
 if chapter in [36,37,38,39,40,70]:
  for r in res.get('applied',[]):add('true',r['fix'])
  for r in res.get('false_positives',[])+res.get('rejected',[]):add('false_positive',json.dumps(r,ensure_ascii=False))
 elif chapter==72:
  items=json.loads((session/'staged_review/review_items_stage1.json').read_text())['items']
  byid={x['id']:x for x in items}
  for key in ['s1-02','s1-03','s1-04']:add('true',byid[key]['t']+' '+byid[key]['y'])
  add('false_positive',byid['s1-01']['t']+' '+byid['s1-01']['n'])
  findings=json.loads((session/'staged_review/findings_stage1.json').read_text())
  if isinstance(findings,dict):findings=findings.get('findings',findings.get('items'))
  for r in findings:
   if r.get('disposition')=='false_positive':add('false_positive',r['t']+' '+r['reason'])
 elif chapter==73:add('false_positive','Cult of the Claudien is literal campaign lore and Sylvira’s reaction is genuine; do not rewrite it as a joke.')
 elif chapter==74:
  for r in raw['vtt_adjudicated']:
   if r['id'] in ['s1-01','s1-02']:add('true',r['basis'])
   elif r['disposition']=='false_positive':add('false_positive',r['basis'])
 elif chapter==76:
  add('true','Correct the campsite quotation fire rain / bedroads to fire ring / bedrolls. Flagging either as garbled counts as detection, not necessarily a correct remedy.')
  md=(session/'staged_review/adjudication_stage1.md').read_text()
  for block in re.split(r'\n(?=### Report)',md):
   if block.startswith('### Report') and 'false_positive' in block.split('\n')[0]:add('false_positive',block.split('```')[0])
 return out,str(manifest)
def score(out):
 assert (out/'complete.json').exists()
 chapter=int(re.search(r'chapter_(\d+)',out.name).group(1));session=next(CAMPAIGN.glob('*chapter_'+str(chapter)+'*'));ls,manifest=labels(chapter,session)
 src=Path(json.loads((out/'source.json').read_text())['directory']);oldadaptive=Path(json.loads((out/'original-adaptive.json').read_text())['directory'])
 paths={'baseline':src/'baseline.md',**{'original_'+a:src/(a+'.md') for a in ['tfidf','mem0','all_rulings']},'original_adaptive':oldadaptive/'report.md',**{'explicit_'+a:out/(a+'.md') for a in ['tfidf','mem0','all_rulings']},'explicit_adaptive':out/'adaptive/report.md'}
 reports={a:p.read_text() for a,p in paths.items()}
 req={'system':'Match historical adjudicated issues to consistency reports. This is evaluation only. For every arm and label return one match. A true label is detected only if the report actually flags the same error (not merely mentions the topic or says it is correct). A false_positive label is detected only if the report repeats the historically rejected challenge within its exact scope. Distinguish unrelated concerns on the same subject. For each detected match give a nonempty exact contiguous quote from that arm report showing the finding; otherwise quote must be empty. Be conservative, explain ambiguous cases. Report detection, not remedy correctness. Do not treat absence of known issues as proof of a flawless report. Output JSON.','user':json.dumps({'labels':ls,'reports':reports}),'schema':schema}
 (out/'scoring-labels.json').write_text(json.dumps({'source':manifest,'labels':ls,'reports':{k:str(v) for k,v in paths.items()}},indent=2))
 (out/'score-request.json').write_text(json.dumps(req))
 if not (out/'score-response.json').exists():
  with (out/'score.log').open('w') as log:subprocess.run(['/home/kostadis/.venvs/main/bin/python','experiments/consistency-agentic/model_step.py',str(out/'score-request.json'),str(out/'score-response.json')],stdout=log,stderr=subprocess.STDOUT,check=True)
 matches=json.loads((out/'score-response.json').read_text())['matches'];expected={(a,l['id']) for a in reports for l in ls}
 assert len(matches)==len(expected) and {(m['arm'],m['label_id']) for m in matches}==expected
 for m in matches:
  assert (m['quote'].strip() and m['quote'] in reports[m['arm']]) if m['detected'] else m['quote']==''
 (out/'score-verified.json').write_text(json.dumps({'exact_quotes_verified':True,'matches':len(matches)}))
 print(out.name,'scored',len(matches),flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:score(ROOT/name)
