"""Deduplicate repeated paragraphs within campaigns, preserving provenance and status."""
import json,re,hashlib
from pathlib import Path
p=Path(__file__).parent/'data';sources=json.loads((p/'sources.json').read_text());seen=set();out=[];removed=0
# Prioritize actual reviewed summaries over repeated bible/derived prose.
ordered=sorted(sources.items(),key=lambda kv:(not kv[1]['relative_path'].startswith('summaries/'),kv[0]))
for id,r in ordered:
 header='';chunks=[]
 for para in re.split(r'\n\s*\n',r['text']):
  norm=' '.join(para.split());key=(r['campaign'],hashlib.sha256(norm.encode()).hexdigest())
  if len(norm.split())>=40:
   if key in seen:removed+=1;continue
   seen.add(key)
  chunks.append(para)
 text='\n\n'.join(chunks)
 out.append(dict(source=id,campaign=r['campaign'],label=r['label'],text=text))
(p/'corpus.json').write_text(json.dumps(out,ensure_ascii=False))
print('records',len(out),'duplicate paragraphs removed',removed,'remaining words',sum(len(r['text'].split()) for r in out))
