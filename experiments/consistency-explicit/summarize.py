"""Aggregate verified score matrices and actual report-body counts."""
import json,re
from pathlib import Path
ROOT=Path('/tmp/consistency-explicit-v1')
rows=[]
for out in sorted(ROOT.iterdir()):
 if not (out/'score-verified.json').exists():continue
 data=json.loads((out/'scoring-labels.json').read_text());labels={l['id']:l for l in data['labels']}
 scorefile=out/'score-reviewed.json'
 if not scorefile.exists():scorefile=out/'score-response.json'
 matches=json.loads(scorefile.read_text())['matches'];arms={}
 for arm,path in data['reports'].items():
  text=Path(path).read_text()
  count=len(re.findall(r'^\s*(?:\d+\.|[-*])\s+\*\*Location:',text,re.M))
  if not count and not re.search('no (?:factual |consistency )?(?:issues|errors|contradictions|inconsistencies)',text,re.I):raise ValueError(('Unknown report format',path))
  relevant=[m for m in matches if m['arm']==arm and m['detected']]
  arms[arm]={'findings':count,'known_true_detected':sum(labels[m['label_id']]['kind']=='true' for m in relevant),'repeated_rejected_topics':sum(labels[m['label_id']]['kind']=='false_positive' for m in relevant)}
 records=json.loads((out/'retrieval.json').read_text())
 rows.append({'session':out.name,'label_count':{k:sum(l['kind']==k for l in labels.values()) for k in ['true','false_positive']},'explicit_records':len(records['records']),'arms':arms,'score_reviewed':(out/'score-reviewed.json').exists()})
(ROOT/'results.json').write_text(json.dumps(rows,indent=2))
print(json.dumps(rows,indent=2))
