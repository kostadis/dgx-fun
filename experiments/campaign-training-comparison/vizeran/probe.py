import json,sys
from pathlib import Path
sys.path.insert(0,'/work')
import run
root=Path('/work/vizeran')
run.evaldata=json.loads((root/'cases.json').read_text())
original_messages=run.messages
original_out=run.OUT
run.OUT=root/'results';run.OUT.mkdir(exist_ok=True)
def messages(row,context):
 if row['kind']=='fact':return original_messages(row,context)
 system='Portray Vizeran DeVir in this custom Out of the Abyss campaign. Reply only with his spoken dialogue in first person, in 1–3 sentences. This is an invented private conversation, not a historical quotation. Follow supplied campaign notes over general published lore. Do not invent past events.'
 question='Situation: '+row['prompt']
 if context:question='Supporting material:\n'+row['evidence']+'\n\n'+question
 return [{'role':'system','content':system},{'role':'user','content':question}]
run.messages=messages
for arm in ['baseline','cpt','sft','cpt-sft']:
 m=run.load(run.ROOT/'base' if arm=='baseline' else original_out/arm/'model')
 run.evaluate(m,arm)
 del m;run.torch.cuda.empty_cache()
print('Vizeran probe complete',flush=True)
