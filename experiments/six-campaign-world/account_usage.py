"""Account recorded local teacher/critic/grader tokens, including superseded requests."""
import json,collections,hashlib
from pathlib import Path
root=Path(__file__).parent; totals=collections.defaultdict(collections.Counter);seen=set();files=[]
for directory,category in [(root/'data/teacher','generation'),(root/'data/audit','source_critique'),(root/'assessment','grading')]:
 for p in sorted(directory.rglob('*-raw.json')):
  obj=json.loads(p.read_text());response=obj.get('response',obj);key=response.get('id') or hashlib.sha256(json.dumps(response,sort_keys=True).encode()).hexdigest()
  if key in seen:continue
  seen.add(key);usage=response.get('usage',{});totals[category]['requests']+=1
  for k in ['prompt_tokens','completion_tokens','total_tokens']:totals[category][k]+=usage.get(k,0)
  totals[category]['missing_usage']+=not bool(usage)
  files.append(dict(path=str(p.relative_to(root)),response_id=key,category=category,usage=usage))
report=dict(categories=dict(totals),total={k:sum(c[k] for c in totals.values()) for k in ['requests','prompt_tokens','completion_tokens','total_tokens','missing_usage']},scope='Recorded local API responses, including superseded generation and failed audit responses; duplicate archived copies counted once by response ID. Excludes any failed request without saved response and primary-agent token usage. No paid per-token inference API used; electricity/hardware cost not measured.')
(root/'assessment').mkdir(exist_ok=True);(root/'assessment/local-api-usage.json').write_text(json.dumps(report,indent=2));(root/'assessment/local-api-usage-files.json').write_text(json.dumps(files,indent=2));print(json.dumps(report,indent=2))
