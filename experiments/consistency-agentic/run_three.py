import os,subprocess,json
from pathlib import Path
root=Path('/tmp/consistency-ten');out=Path('/tmp/consistency-agentic-three');out.mkdir(exist_ok=True)
for chapter in ['72','73','74']:
 source=next(p for p in root.iterdir() if p.is_dir() and 'chapter_'+chapter in p.name);dest=out/source.name;dest.mkdir(exist_ok=True)
 env={**os.environ,'AGENTIC_OUTPUT':str(dest),'AGENTIC_SOURCE':str(source),'AGENTIC_COLLECTION':'rulings','AGENTIC_USER':'replay'}
 if (dest/'completion.json').exists():continue
 for python,script,args in [('/home/kostadis/.venvs/main/bin/python','experiments/consistency-agentic/model_step.py',['capture']),('/tmp/clef-mem0-venv/bin/python','experiments/consistency-agentic/run.py',[])]:
  with (dest/(Path(script).stem+'.log')).open('w') as f:r=subprocess.run([python,script,*args],env=env,stdout=f,stderr=subprocess.STDOUT)
  if r.returncode:raise RuntimeError(f'{chapter} {script} failed; see log')
 print(chapter,json.loads((dest/'completion.json').read_text()),flush=True)
