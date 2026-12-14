import json
from pathlib import Path
from huggingface_hub import HfApi,snapshot_download
root=Path('/trial');repo='google/gemma-4-E4B-it'
info=HfApi().model_info(repo)
(root/'model-pin.json').write_text(json.dumps({'repo':repo,'revision':info.sha},indent=2))
snapshot_download(repo,revision=info.sha,local_dir=root/'base',allow_patterns=['*.json','*.safetensors','*.model','*.jinja','tokenizer*'],max_workers=4)
print('DOWNLOAD_COMPLETE',flush=True)
