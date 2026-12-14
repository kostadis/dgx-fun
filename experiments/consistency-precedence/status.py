from pathlib import Path
R=Path('/tmp/consistency-precedence-v1')
for p in sorted(R.iterdir()):
 if not p.is_dir():continue
 flags=[a for a in ['control','precedence','coverage','both'] if (p/(a+'-done.json')).exists()]
 if (p/'score-verified.json').exists():flags.append('scored')
 if (p/'score-reviewed.json').exists():flags.append('reviewed')
 print(p.name,', '.join(flags))
