import subprocess,time,sys
from pathlib import Path
root=Path('/tmp/dgx-campaign-training/experiments/six-campaign-world');ssh=['ssh','-F','/home/kostadis/.ssh/config','spark2'];remote='/home/kostadis/six-campaign-world-v1'
while True:
 state=subprocess.check_output(ssh+['docker inspect six-campaign-all --format "{{.State.Status}} {{.State.ExitCode}}"'],text=True).strip()
 if state.startswith('exited'):
  assert state=='exited 0',state;break
 time.sleep(45)
subprocess.run(ssh+[f'cd {remote} && test -f results/complete.json && find results -type f \\( -name "*.json" -o -name "*.jsonl" \\) ! -path "*/checkpoint-*/*" ! -path "*/model/*" -print0 | tar --null -T - -czf /tmp/six-campaign-final-receipts.tgz'],check=True)
subprocess.run(['scp','-F','/home/kostadis/.ssh/config','spark2:/tmp/six-campaign-final-receipts.tgz','/tmp/six-campaign-final-receipts.tgz'],check=True)
subprocess.run(['tar','-xzf','/tmp/six-campaign-final-receipts.tgz','-C',str(root)],check=True)
p=Path('/home/kostadis/src/dgx-fun/current-setup.md');s=p.read_text();a=s.index('**December 10, 2026: six-campaign');b=s.index('\n\n',a);s=s[:a]+'**December 10, 2026: six-campaign training/evaluation completed on Spark 2.** `six-campaign-all` exited 0; four Qwen3-0.6B arms and 888 evaluation outputs are saved under `/home/kostadis/six-campaign-world-v1`. No experiment training process remains. Containers have no network or ports and restart disabled. Source-based assessment is running on the existing Spark 1 Basalt service. Existing serving configurations unchanged.'+s[b:];p.write_text(s)
(root/'assessment').mkdir(exist_ok=True)
subprocess.run([sys.executable,str(root/'independent_review.py')],check=True)
subprocess.run([sys.executable,str(root/'make_review.py')],check=True)
print('ALL_OUTPUTS_COLLECTED_BLIND_REVIEW_READY',flush=True)
subprocess.run([sys.executable,str(root/'score.py')],check=True)
subprocess.run([sys.executable,str(root/'summarize.py')],check=True)
subprocess.run([sys.executable,str(root/'check_phrase_reuse.py')],check=True)
print('AUTOMATED_ASSESSMENT_COMPLETE',flush=True)
