from pathlib import Path
root=Path('/tmp/consistency-two-pass-v1')
for p in sorted(root.glob('*/prepared.json')):
 d=p.parent
 names=[n for n in ['fresh_combined','discovery','filter','score'] if (d/(n+'-response.json')).exists()]
 if (d/'complete.json').exists():names.append('complete')
 if (d/'score-reviewed.json').exists():names.append('reviewed')
 print(d.name,', '.join(names))
