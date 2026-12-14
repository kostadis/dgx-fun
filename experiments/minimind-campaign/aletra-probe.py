"""Inference-only Aletra roleplay probe of the six-epoch campaign model."""
import sys,json,hashlib
from pathlib import Path
import torch
from tokenizers import Tokenizer
root=Path('/work');sys.path.insert(0,str(root/'upstream'))
from model.model_minimind import MiniMindConfig,MiniMindForCausalLM
torch.set_num_threads(8)
tok=Tokenizer.from_file(str(root/'run/tokenizer.json'))
p=root/'run-extended-retry/checkpoint-004244.pt'
m=MiniMindForCausalLM(MiniMindConfig(vocab_size=8000,hidden_size=768,num_hidden_layers=8,max_position_embeddings=512)).cuda()
s=torch.load(p,map_location='cpu',weights_only=True);m.load_state_dict(s['model']);del s;m.eval()
prompts=[('direct','Pretend to be Aletra Sotorra. Speak in character. Valphine asks: "Why should I trust you?"\nAletra:'),('completion','Campaign: Phandalin\n\nValphine asked, "Why should I trust you?"\nAletra Sotorra said, "'),('grounded','Campaign: Phandalin\n\nAletra Sotorra is Valphine\'s sister. She is cold, pragmatic, and driven by profit. She wants to restore House Sotorra and wants Valphine to abandon Lathander and rejoin the family.\n\nValphine asked, "Why should I trust you?"\nAletra said, "')]
results=[]
with torch.inference_mode(),torch.autocast('cuda',dtype=torch.bfloat16):
 for label,prompt in prompts:
  for mode in ('greedy','sampled'):
   x=torch.tensor([tok.encode(prompt).ids],device='cuda');n=x.shape[1];g=torch.Generator(device='cuda').manual_seed(604)
   for _ in range(120):
    logits=m(x[:,-512:],logits_to_keep=1).logits[:,-1,:].float()
    if mode=='greedy':nxt=logits.argmax(-1,keepdim=True)
    else:
     v,i=torch.topk(logits/0.8,40,dim=-1);nxt=i.gather(-1,torch.multinomial(v.softmax(-1),1,generator=g))
    x=torch.cat([x,nxt],dim=1)
    if nxt.item()==2:break
   results.append(dict(condition=label,mode=mode,prompt=prompt,generated=tok.decode(x[0,n:].tolist())))
r=dict(checkpoint_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),temperature=0.8,top_k=40,seed=604,max_new_tokens=120,results=results)
out=root/'aletra-probe.json'
with out.open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r,indent=2))
