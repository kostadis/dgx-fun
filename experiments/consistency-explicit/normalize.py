"""Normalize frozen memory records without target or scoring-label access."""
import json, subprocess, hashlib
from pathlib import Path
ROOT=Path('/tmp/consistency-explicit-v1'); ROOT.mkdir(exist_ok=True)
SOURCES=sorted(p.parent for p in Path('/tmp/consistency-ten').glob('*/retrieval.json'))+[Path('/tmp/consistency-full-replay')]
STEP='experiments/consistency-agentic/model_step.py'
fields={k:{'type':'string'} for k in ['scope','status','constraint','evidence']}
fields['record_id']={'type':'integer'}
schema={'type':'object','properties':{'rules':{'type':'array','items':{'type':'object','properties':fields,'required':list(fields),'additionalProperties':False}}},'required':['rules'],'additionalProperties':False}
for src in SOURCES:
 name=src.name if src.name!='consistency-full-replay' else 'chapter_76'
 out=ROOT/name;out.mkdir(exist_ok=True)
 records=json.loads((src/'retrieval.json').read_text())['records']
 (out/'source.json').write_text(json.dumps({'directory':str(src),'sha256':hashlib.sha256((src/'retrieval.json').read_bytes()).hexdigest()}))
 req={'system':'Rewrite historical campaign review records into explicit atomic constraints. You are a faithful editor, not a consistency checker. Split independently applicable constraints. Preserve names, temporal scope, exceptions, uncertainty, and approval status. Never promote a proposed, pending, deferred, or rejected change to approved canon. If the record lacks enough detail, explicitly say so; do not invent a rule. Each source record must have at least one entry, using a non-actionable entry for administrative or ambiguous records. Evidence must be a nonempty exact contiguous excerpt from that record. No new facts or inferred approvals. Output JSON only.','user':json.dumps([{'record_id':i,**r} for i,r in enumerate(records)]),'schema':schema}
 (out/'normalize-request.json').write_text(json.dumps(req))
 if not (out/'normalize-response.json').exists():
  with (out/'normalize.log').open('w') as log:
   subprocess.run(['/home/kostadis/.venvs/main/bin/python',STEP,str(out/'normalize-request.json'),str(out/'normalize-response.json')],stdout=log,stderr=subprocess.STDOUT,check=True)
 rules=json.loads((out/'normalize-response.json').read_text())['rules']
 assert set(r['record_id'] for r in rules)==set(range(len(records))),name
 for r in rules:
  assert r['evidence'].strip() and r['evidence'] in records[r['record_id']]['text'],(name,r)
 explicit=[{'source':records[r['record_id']]['source'],'original_record_id':r['record_id'],'text':f"Scope: {r['scope']}\nStatus: {r['status']}\nConstraint: {r['constraint']}\nOriginal evidence: {r['evidence']}"} for r in rules]
 if (out/'retrieval.json').exists():
  assert json.loads((out/'retrieval.json').read_text())['records']==explicit, 'Changed normalized records require a fresh run directory'
 else:
  (out/'retrieval.json').write_text(json.dumps({'records':explicit},indent=2))
 print(name,len(records),'records ->',len(rules),'explicit entries; evidence verified',flush=True)
