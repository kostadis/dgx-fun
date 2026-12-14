"""Diagnostic flags, not automatic identity-error scores."""
import json,re,collections
from pathlib import Path
p=Path(__file__).parent;train=json.loads((p/'data/train.json').read_text());cases={r['id']:r for r in json.loads((p/'data/eval.json').read_text())}
def words(s):return re.findall(r"\w+",s.casefold())
def grams(s,n=8):
 w=words(s);return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
index=collections.defaultdict(list)
for r in train:
 if r['kind']=='roleplay':
  for g in grams(r['answer']):index[g].append(dict(id=r['id'],campaign=r['campaign'],actor=r['actor']))
flags=[]
for f in (p/'results').glob('*/outputs.jsonl'):
 for l in f.read_text().splitlines():
  r=json.loads(l);case=cases[r['id']]
  if case['kind']!='roleplay':continue
  matches=[]
  for g in grams(r['answer']):
   for source in index.get(g,[]):
    if source['actor'].casefold()!=case['actor'].casefold():matches.append(dict(phrase=' '.join(g),training=source))
  if matches:flags.append(dict(arm=r['arm'],id=r['id'],context=r['context'],target_actor=case['actor'],matches=matches))
(p/'assessment/phrase-reuse-flags.json').write_text(json.dumps(dict(note='Exact 8-word overlap with differently named training actors. Aliases/common phrases require manual review; not automatic failure.',flags=flags),indent=2))
print(len(flags),'outputs flagged')
