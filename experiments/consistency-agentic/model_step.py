import json,sys,runpy,os
from pathlib import Path
import campaignlib
from campaignlib.api.codex_cli import _codex_cli_generate
base=Path(os.environ.get('AGENTIC_OUTPUT','/tmp/consistency-agentic'));base.mkdir(parents=True,exist_ok=True)
if sys.argv[1]=='capture':
 def capture(client,system,prompt,model,**kwargs):
  (base/'input.json').write_text(json.dumps({'system':system,'prompt':prompt}));raise StopIteration
 campaignlib.stream_api=capture
 cmd=json.load(open(Path(os.environ.get('AGENTIC_SOURCE','/tmp/consistency-full-replay'))/'baseline-command.json'));sys.argv=cmd[1:]
 try:runpy.run_path(cmd[1],run_name='__main__')
 except StopIteration:pass
else:
 req=json.load(open(sys.argv[1]));result=_codex_cli_generate(system=req['system'],user=req['user'],model='gpt-6.1-sol',reasoning_effort='medium',output_schema=req['schema']);Path(sys.argv[2]).write_text(result)
