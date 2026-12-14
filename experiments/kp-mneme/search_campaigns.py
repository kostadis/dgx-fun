import subprocess,json,time,concurrent.futures
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CAMPAIGNS={'Phandalin':'/home/kostadis/phandalin/Phandalin','drow-empire':'/home/kostadis/drow-empire/drow-empire','todq':'/home/kostadis/todq/todq','stormgiants':'/home/kostadis/storm-giant/stormgiants','out-of-the-abyss':'/home/kostadis/out-of-the-abyss/out-of-the-abyss','curse-of-strahd':'/home/kostadis/curse-of-strahd/curse-of-strahd'}
def search(pair):
 name,path=pair;assert Path(path).is_dir();cmd=['/home/kostadis/.venvs/main/bin/mneme','mp','search',name,'KP motivation goals wants','--dir',path,'--results','5'];start=time.monotonic();r=subprocess.run(cmd,capture_output=True,text=True,timeout=180);(ROOT/(name+'-results.txt')).write_text(r.stdout);(ROOT/(name+'-stderr.txt')).write_text(r.stderr);receipt=dict(campaign=name,path=path,query='KP motivation goals wants',command=cmd,exit_code=r.returncode,seconds=time.monotonic()-start);(ROOT/(name+'-receipt.json')).write_text(json.dumps(receipt,indent=2));print(name,r.returncode,round(receipt['seconds'],2),flush=True);return receipt
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:rows=list(pool.map(search,CAMPAIGNS.items()))
(ROOT/'search-summary.json').write_text(json.dumps(rows,indent=2))
