import json,subprocess,tarfile,io,hashlib
from pathlib import Path
import yaml
repo=Path('/home/kostadis/out-of-the-abyss');base=Path('/tmp/consistency-ten');base.mkdir(exist_ok=True)
selected=json.load(open('/tmp/consistency-ten-selected.json'));out=[]
for r in selected:
 d=yaml.safe_load((repo/r['manifest']).read_text());d=d.get('consistency_check',d)
 dest=base/r['session'];dest.mkdir(exist_ok=True)
 if not (dest/'out-of-the-abyss/config').exists():
  data=subprocess.check_output(['git','-C',str(repo),'archive',r['snapshot'],'out-of-the-abyss/config','out-of-the-abyss/docs','out-of-the-abyss/notes',str(Path(r['targets'][0]).parent)])
  with tarfile.open(fileobj=io.BytesIO(data)) as t:t.extractall(dest,filter='tar')
 camp=dest/'out-of-the-abyss';context=[]
 for item in d['sources']['context']:
  path=item['path'] if isinstance(item,dict) else item
  if 'out-of-the-abyss/' in path:path=path.split('out-of-the-abyss/')[-1]
  path=path.removeprefix('../');context.append(str(camp/path))
 missing=[p for p in context if not Path(p).is_file()]
 checks={'missing_context':missing,'config':(camp/'config/config.yaml').is_file(),'registry':(camp/'docs/entity_registry.yaml').is_file(),'misplaced_config':(camp/'config.yaml').exists()}
 r.update(directory=str(dest),context=context,preflight=checks,target=str(dest/r['targets'][0]))
 r['target_sha256']=hashlib.sha256(Path(r['target']).read_bytes()).hexdigest()
 out.append(r);print(r['session'],checks,flush=True)
(base/'selection.json').write_text(json.dumps(out,indent=2))
