import json,re
from pathlib import Path
root=Path('/tmp/consistency-explicit-v1')
for p in sorted(root.iterdir()):
 if not p.is_dir():continue
 flags=[]
 for f,name in [('normalize-response.json','rewritten'),('normalization-reviewed.json','reviewed'),('tfidf.done.json','tfidf'),('mem0.done.json','mem0'),('all_rulings.done.json','all'),('adaptive/completion.json','adaptive'),('complete.json','complete'),('score-verified.json','scored')]:
  if (p/f).exists():flags.append(name)
 print(p.name,', '.join(flags))
