import json,time
from pathlib import Path
import run
model=run.load(run.OUT/'sft/model');model.eval()
notes=Path('/work/probes/kp-motivation-notes.txt').read_text()
messages=[{'role':'system','content':'Answer this campaign-world question accurately and briefly. Distinguish played events, reported beliefs, GM secrets and future plans. Respect the stated viewpoint and knowledge boundary. If the answer is unknown, say so. Do not invent facts or references.'},{'role':'user','content':'Supporting material (GM notes; distinguish motives from possible future outcomes):\n'+notes+"\n\nWhat is KP's motivation?"}]
x=run.tok.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,enable_thinking=False,return_tensors='pt',return_dict=False).cuda();run.seed();start=time.monotonic()
with run.torch.inference_mode(),run.torch.autocast('cuda',dtype=run.torch.bfloat16):
 out=model.generate(x,max_new_tokens=120,do_sample=True,temperature=.7,top_p=.9,top_k=20,pad_token_id=run.tok.eos_token_id,eos_token_id=run.tok.eos_token_id)
ids=out[0,x.shape[1]:].tolist();record=dict(arm='sft',model='six-campaign Qwen3-0.6B SFT',context=True,messages=messages,seed=604,temperature=.7,top_p=.9,top_k=20,max_new_tokens=120,input_tokens=x.shape[1],output_tokens=len(ids),seconds=time.monotonic()-start,finish_reason='stop' if ids[-1]==run.tok.eos_token_id else 'length',answer=run.tok.decode(ids,skip_special_tokens=True));Path('/work/probes/kp-motivation-with-notes-response.json').write_text(json.dumps(record,indent=2));print(json.dumps(record,indent=2))
