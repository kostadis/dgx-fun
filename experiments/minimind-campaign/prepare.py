"""Read-only campaign snapshot; exclude metadata and preserve source hashes."""
import hashlib
import json
import re
from pathlib import Path

root = Path('/home/kostadis/src/campaigns-public')
out = Path('/tmp/minimind-campaign-v1')
records = []
for path in sorted(root.glob('*/**/*.md')):
    rel = path.relative_to(root)
    if len(rel.parts) < 3 or rel.parts[1] not in ('summaries', 'npcs'):
        continue
    raw = path.read_bytes()
    text = raw.decode('utf-8')
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S).strip()
    text = re.sub(r'^---\n.*?\n---\n', '', text, count=1, flags=re.S).strip()
    records.append(dict(path=str(rel), sha256=hashlib.sha256(raw).hexdigest(),
                        split='validation' if rel.parts[0] == 'Hillsfar' else 'train',
                        text=f'Campaign: {rel.parts[0]}\nDocument: {path.stem}\n\n{text}'))
assert records and {r['split'] for r in records} == {'train', 'validation'}
with (out / 'corpus.jsonl').open('x') as f:
    for r in records:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
manifest = [{k:v for k,v in r.items() if k != 'text'} for r in records]
(out / 'sources.json').write_text(json.dumps(manifest, indent=2))
print(json.dumps({s: {'documents':sum(r['split']==s for r in records),
                      'words':sum(len(r['text'].split()) for r in records if r['split']==s)}
                  for s in ('train','validation')}, indent=2))
