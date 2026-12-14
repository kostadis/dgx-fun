"""Freeze training inputs only after source critique; retain actual coverage."""
import json,hashlib,collections
from pathlib import Path
from checks import validate
p=Path(__file__).parent/'data';j=lambda name:json.loads((p/name).read_text())
sources=j('sources.json');train=j('train.json');ev=j('eval.json');validate(train,ev,sources)
assert len({r['id'] for r in ev})==len(ev)
assert len({r['id'] for r in train})==len(train)
counts=collections.Counter((r['campaign'],r['kind']) for r in train)
assert len({c for c,k in counts})==6
assert all(counts[c,k]>0 for c in {r['campaign'] for r in train} for k in ['fact','boundary','roleplay','hypothesis'])
assert all(k in {'fact','boundary','roleplay','hypothesis'} for c,k in counts)
assert hashlib.sha256((p/'eval.json').read_bytes()).hexdigest()==j('eval-freeze.json')['sha256']
for name,digest in j('corpus-manifest.json').items():assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest,name
coverage=dict(train=len(train),eval=len(ev),training_by_campaign_kind={f'{c}/{k}':n for (c,k),n in sorted(counts.items())},eval_by_campaign_kind=dict(collections.Counter(r['campaign']+'/'+r['kind'] for r in ev)),characters={c:sorted({r['actor'] for r in train if r['campaign']==c and r['kind']=='roleplay'}) for c in {r['campaign'] for r in train}})
(p/'final-coverage.json').write_text(json.dumps(coverage,indent=2))
files=['sources.json','corpus.json','train.json','eval.json','eval-freeze.json','final-coverage.json','evaluation-errata.json']
(p/'input-manifest.json').write_text(json.dumps({name:hashlib.sha256((p/name).read_bytes()).hexdigest() for name in files},indent=2))
print(json.dumps(coverage,indent=2))
