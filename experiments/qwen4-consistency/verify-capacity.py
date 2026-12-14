"""Audit token usage and reconstructed final text for the capacity probe."""
from pathlib import Path
import json,hashlib
r=Path('/tmp/qwen4-capacity-v1')
p=json.loads((r/'payload.json').read_text());receipt=json.loads((r/'result.json').read_text());expected=json.loads((r/'expected.json').read_text())
events=[json.loads(l) for l in (r/'events.jsonl').read_text().splitlines()]
parts=[];usage=None;finish=None;reasoning=''
for e in events:
 if e.get('usage'):usage=e['usage']
 for c in e.get('choices',[]):
  delta=c.get('delta',{});parts.append(delta.get('content') or '');reasoning+=delta.get('reasoning') or delta.get('reasoning_content') or ''
  if c.get('finish_reason'):finish=c['finish_reason']
assert ''.join(parts)==(r/'response.txt').read_text()
assert usage==receipt['usage'] and finish==receipt['finish_reason']=='stop'
assert receipt['payload_sha256']==hashlib.sha256((r/'payload.json').read_bytes()).hexdigest()
assert usage['prompt_tokens']==receipt['prompt_count_preflight']
assert usage['prompt_tokens']+p['max_tokens']<=1048576
assert usage['total_tokens']==usage['prompt_tokens']+usage['completion_tokens']
assert not reasoning and usage['completion_tokens_details']['reasoning_tokens']==0
assert receipt['correct_facts']==sum(receipt['returned'].get(k)==v for k,v in expected.items())
result={'integrity_passed':True,'configured_context_limit':1048576,**receipt}
(r/'verification.json').write_text(json.dumps(result,indent=2))
Path('experiments/qwen4-consistency/capacity-results.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
