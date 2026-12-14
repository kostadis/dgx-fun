import time,json,subprocess
from pathlib import Path
root=Path('/tmp/dgx-campaign-training/experiments/six-campaign-world'); d=root/'data'
while not (d/'train.json').exists():time.sleep(15)
rows=json.loads((d/'train.json').read_text()); exc=json.loads((d/'manual-training-exclusions.json').read_text())['exclusions']; removed=[r['id'] for r in rows if r['id'] in exc]; rows=[r for r in rows if r['id'] not in exc]
(d/'train.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False)); (d/'manual-training-exclusions-applied.json').write_text(json.dumps(dict(removed_from_automatic_accepts=removed,remaining=len(rows)),indent=2))
subprocess.run(['python',str(root/'finalize_data.py')],check=True)
c=json.loads((d/'final-coverage.json').read_text());assert all(len(v)>=3 for v in c['characters'].values()),c['characters']
ssh=['ssh','-F','/home/kostadis/.ssh/config','spark2'];scp=['scp','-F','/home/kostadis/.ssh/config']; remote='/home/kostadis/six-campaign-world-v1'
subprocess.run(scp+[str(d/x) for x in ['train.json','final-coverage.json','input-manifest.json']]+['spark2:'+remote+'/data/'],check=True)
subprocess.run(scp+[str(root/'check_sft.py'),'spark2:'+remote+'/'],check=True)
cmd=f'docker run --rm --name six-campaign-mask-check --network none --memory 6g --memory-swap 6g --cpus 4 -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -v {remote}:/work -v /home/kostadis/campaign-training-comparison-v1/base:/work/base:ro -w /work --entrypoint python3 sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2 /work/check_sft.py'
subprocess.run(ssh+[cmd],check=True)
state=subprocess.check_output(ssh+['docker inspect six-campaign-corpus --format "{{.State.Status}} {{.State.ExitCode}}"'],text=True).strip();assert state=='exited 0',state
subprocess.run(ssh+['bash '+remote+'/launch.sh all'],check=True)
p=Path('/home/kostadis/src/dgx-fun/current-setup.md'); s=p.read_text();a=s.index('**December 10, 2026: six-campaign');b=s.index('\n\n',a);s=s[:a]+f'**December 10, 2026: six-campaign supervised training running on Spark 2.** `six-campaign-all` resumes the completed baseline/CPT stage (444 outputs) and trains SFT from the pinned base and CPT+SFT from the saved corpus model. Final accepted training examples: {len(rows)}; CPU tokenizer/masking validation passed before launch. Finite 24 GiB/no-swap container, no network or ports, restart disabled. Existing serving configurations unchanged. Experiment root `/home/kostadis/six-campaign-world-v1`.'+s[b:];p.write_text(s)
with (root/'LEDGER.md').open('a') as f:f.write(f'\nFinal training set {len(rows)} after automatic critique and independent source spotcheck exclusions ({removed}). Manifest frozen; all-example CPU token/mask check passed; six-campaign-all launched after corpus exit0.\n')
print('FINAL_DATA_AND_SFT_LAUNCH_COMPLETE',flush=True)
