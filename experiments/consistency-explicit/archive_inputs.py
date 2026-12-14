"""Make saved experiment evidence self-contained before copying to private archive."""
import json,shutil,hashlib
from pathlib import Path
ROOT=Path('/tmp/consistency-explicit-v1')
for out in sorted(p.parent for p in ROOT.glob('*/source.json')):
 assert (out/'complete.json').exists()
 src=Path(json.loads((out/'source.json').read_text())['directory']);controls=out/'controls';controls.mkdir(exist_ok=True)
 for arm in ['baseline','tfidf','mem0','all_rulings']:
  for suffix in ['.md','-command.json','.log','-memory.md']:
   p=src/(arm+suffix)
   if p.exists():shutil.copyfile(p,controls/p.name)
 shutil.copyfile(src/'retrieval.json',out/'original-retrieval.json')
 target=Path(json.loads((src/'baseline-command.json').read_text())[2]);shutil.copyfile(target,out/'frozen-target.md')
 original_adaptive=Path(json.loads((out/'original-adaptive.json').read_text())['directory'])
 shutil.copytree(original_adaptive,controls/'adaptive',dirs_exist_ok=True)
 rows=json.loads(Path('/tmp/consistency-ten/selection.json').read_text());row=next((r for r in rows if r['directory']==str(src)),None)
 if row:(out/'snapshot-selection.json').write_text(json.dumps(row,indent=2))
 evidence='# Explicit historical memory entries\n\n'
 for i,r in enumerate(json.loads((out/'retrieval.json').read_text())['records']):
  evidence+=f"## {i}: original record {r['original_record_id']}\n\nSource: {r['source']}\n\n{r['text']}\n\n"
 (out/'explicit-rulings.md').write_text(evidence)
code=ROOT/'runner';code.mkdir(exist_ok=True)
for folder in ['consistency-explicit','consistency-agentic','consistency-mem0']:
 for p in (Path('experiments')/folder).glob('*.py'):
  dest=code/folder;dest.mkdir(exist_ok=True);shutil.copyfile(p,dest/p.name)
files=[p for p in ROOT.rglob('*') if p.is_file() and 'qdrant' not in p.parts and '__pycache__' not in p.parts and p.name!='archive-hashes.json']
(ROOT/'archive-hashes.json').write_text(json.dumps({str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},indent=2))
print('Prepared',len(files),'hashed evidence files; regenerable Qdrant indexes omitted from checksum manifest')
