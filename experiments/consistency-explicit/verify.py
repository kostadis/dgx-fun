"""Validate artifacts and comparisons before reporting completion."""
import json,hashlib
from pathlib import Path
ROOT=Path('/tmp/consistency-explicit-v1');dirs=sorted(p.parent for p in ROOT.glob('*/source.json'));assert len(dirs)==10
verified=[]
for out in dirs:
 for name in ['complete.json','normalization-reviewed.json','score-reviewed.json','score-verified.json']:assert (out/name).exists(),(out.name,name)
 source=json.loads((out/'source.json').read_text());src=Path(source['directory']);original_bytes=(src/'retrieval.json').read_bytes();assert hashlib.sha256(original_bytes).hexdigest()==source['sha256']
 assert [q['query'] for q in json.loads(original_bytes)['queries']]==[q['query'] for q in json.loads((out/'retrieval.json').read_text())['queries']]
 original=json.loads(original_bytes)['records'];rules=json.loads((out/'normalize-response.json').read_text())['rules'];explicit=json.loads((out/'retrieval.json').read_text())['records']
 assert {r['record_id'] for r in rules}==set(range(len(original)))
 assert len(rules)==len(explicit)
 for rule,record in zip(rules,explicit):
  assert rule['evidence'].strip() and rule['evidence'] in original[rule['record_id']]['text']
  assert record['text']==f"Scope: {rule['scope']}\nStatus: {rule['status']}\nConstraint: {rule['constraint']}\nOriginal evidence: {rule['evidence']}"
 for arm in ['tfidf','mem0','all_rulings']:
  old=json.loads((src/(arm+'-command.json')).read_text());new=json.loads((out/(arm+'-command.json')).read_text());old[old.index(str(src/(arm+'-memory.md')))]=str(out/(arm+'-memory.md'));old[old.index('--output')+1]=str(out/(arm+'.md'));assert old==new
  receipt=json.loads((out/(arm+'.done.json')).read_text());assert hashlib.sha256((out/(arm+'.md')).read_bytes()).hexdigest()==receipt['sha256']
 target=Path(json.loads((src/'baseline-command.json').read_text())[2]);assert hashlib.sha256(target.read_bytes()).hexdigest()==json.loads((out/'complete.json').read_text())['target_sha256']
 oldadaptive=Path(json.loads((out/'original-adaptive.json').read_text())['directory']);assert json.loads((oldadaptive/'input.json').read_text())==json.loads((out/'adaptive/input.json').read_text())
 for folder in [oldadaptive,out/'adaptive']:
  assert json.loads((folder/'completion.json').read_text())['finished']
  actions=[s['assistant']['action'] for s in json.loads((folder/'trace.json').read_text()) if 'assistant' in s];assert actions[-1]=='final' and 'search' in actions and 'read' in actions
 labels=json.loads((out/'scoring-labels.json').read_text());reports={a:Path(p).read_text() for a,p in labels['reports'].items()};matches=json.loads((out/'score-reviewed.json').read_text())['matches']
 expected={(a,l['id']) for a in reports for l in labels['labels']};assert len(matches)==len(expected) and {(m['arm'],m['label_id']) for m in matches}==expected
 for m in matches:
  assert (m['quote'].strip() and m['quote'] in reports[m['arm']]) if m['detected'] else m['quote']==''
 verified.append({'session':out.name,'source_records':len(original),'explicit_entries':len(explicit),'target_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'same_adaptive_input':True,'score_matches':len(matches)})
(ROOT/'verification.json').write_text(json.dumps({'verified':True,'sessions':verified},indent=2));print('VERIFIED',len(verified),'sessions; source evidence, unchanged commands/targets, identical adaptive inputs, receipts, reviewed scoring quotes')
