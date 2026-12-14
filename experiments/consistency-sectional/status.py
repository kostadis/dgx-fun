from pathlib import Path
import json
root=Path('/tmp/consistency-sectional-v1')
for p in sorted(root.glob('*/prepared.json')):
 d=p.parent;meta=json.loads(p.read_text());n=len(list(d.glob('local-*-response.json')))
 flags=[s for s in ['whole-check','whole-reconcile','section-reconcile','score'] if (d/(s+'-response.json')).exists()]
 if (d/'complete.json').exists():flags.append('complete')
 if (d/'score-reviewed.json').exists():flags.append('reviewed')
 print(d.name,f"{n}/{meta['chunks']} local",', '.join(flags))
