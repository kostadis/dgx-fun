import json,sys
from pathlib import Path
from campaignlib.api.codex_cli import _codex_cli_generate
req=json.loads(Path(sys.argv[1]).read_text())
result=_codex_cli_generate(system=req['system'],user=req['user'],model='gpt-6.1-sol',reasoning_effort='medium')
Path(sys.argv[2]).write_text(result)
