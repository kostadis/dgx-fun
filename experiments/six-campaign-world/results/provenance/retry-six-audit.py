import json,urllib.request,subprocess,sys,shutil
from pathlib import Path
root=Path('/tmp/dgx-campaign-training/experiments/six-campaign-world');p=root/'data/audit'; stem='train-Phandalin-01-a63a9f8da31c097c';f=p/(stem+'.json');raw=p/(stem+'-raw.json'); saved=p/'invalid-responses';saved.mkdir(exist_ok=True)
payload=json.loads(raw.read_text())['request']; ids=payload['response_format']['json_schema']['schema']['properties']['judgments']['items']['properties']['id']['enum']
for src in [f,raw]:shutil.copy2(src,saved/src.name)
payload['messages'][0]['content']+='\nReturn exactly one final judgment for EACH of these IDs, without revising or duplicating any ID: '+json.dumps(ids)
req=urllib.request.Request('http://192.168.1.147:8001/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
res=json.load(urllib.request.urlopen(req,timeout=1200)); (p/(stem+'-retry-raw.json')).write_text(json.dumps(dict(request=payload,response=res)))
obj=json.loads(res['choices'][0]['message']['content']);jud=obj['judgments'];assert len(jud)==len(ids) and {x['id'] for x in jud}==set(ids);assert all(type(x['accept']) is bool for x in jud)
f.write_text(json.dumps(obj,indent=2)); print('RETRY_VALIDATED',flush=True)
with (root/'LEDGER.md').open('a') as h:h.write('\nSource audit response Phandalin-01 repeated ID09 and omitted ID11. Strict ID validation stopped pipeline. Original raw response retained in audit/invalid-responses; retry with explicit unique ID list validated before resuming cached audits. No training/evaluation questions changed.\n')
subprocess.run([sys.executable,str(root/'audit_data.py'),'train'],check=True)
(root/'data/train.json').write_bytes((root/'data/train-audited.json').read_bytes());print('DATA_PIPELINE_COMPLETE',flush=True)
