import json,math
from pathlib import Path
from transformers import AutoTokenizer
p=Path('/work');tok=AutoTokenizer.from_pretrained(p/'base',local_files_only=True);by={};maxprefix=0
for r in json.loads((p/'data/corpus.json').read_text()):
 prefix=tok.encode(f"Campaign: {r['campaign']}\nSource: {r['source']}\nRecord type: {r['label']}. Interpret mixed records section by section; plans are not completed events.\n",add_special_tokens=False)
 assert len(prefix)<256;maxprefix=max(maxprefix,len(prefix));n=len(tok.encode(r['text'],add_special_tokens=False))+1;blocks=math.ceil(n/(512-len(prefix)))
 d=by.setdefault(r['campaign'],dict(content_tokens=0,blocks=0,tokens_with_repeated_labels=0));d['content_tokens']+=n;d['blocks']+=blocks;d['tokens_with_repeated_labels']+=n+blocks*len(prefix)
(p/'token-preflight.json').write_text(json.dumps(dict(campaigns=by,max_prefix_tokens=maxprefix,blocks=sum(v['blocks'] for v in by.values())),indent=2));print((p/'token-preflight.json').read_text())
