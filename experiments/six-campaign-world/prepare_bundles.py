import json,re
from pathlib import Path
p=Path(__file__).parent/'data';sources=json.loads((p/'sources.json').read_text())
actors={
'drow-empire':['bayard','rimardo','kp'],
'todq':['milo-goodbarrel','whistler','stroud'],
'stormgiants':['iymrith','harshnag','hekaton'],
'Phandalin':['aletra-sotorra','tamsin','falcon-the-hunter'],
'out-of-the-abyss':['vizeran','grin','jarlaxle-baenre'],
'curse-of-strahd':['strahd-von-zarovich','ezmerelda-d-avenir','rudolph-van-richten']}
# Resolve source ids explicitly; no guessed NPC files silently substituted.
for c,names in actors.items():
 for name in names:
  hits=[k for k in sources if k.startswith(c+'/') and name in k.lower()]
  print(c,name,hits[:5])
actors['out-of-the-abyss']=['Vizeran DeVir','Daz','Thorin']
actor_sources={c:[c+'/docs/npcs/'+name+'.md' for name in ns] for c,ns in actors.items() if c!='out-of-the-abyss'}
actor_sources['out-of-the-abyss']=['out-of-the-abyss/notes/vizeran-devir_strategy.md','out-of-the-abyss/voice/daz_voice.md','out-of-the-abyss/voice/thorin_voice.md']
def excerpt(text,offset=0,limit=850):
 paras=text.split('\n\n');chosen=[];words=0
 for para in paras[offset:]:
  n=len(para.split())
  if words+n>limit:break
  chosen.append(para);words+=n
 return '\n\n'.join(chosen)
bundles=[]
for c,ids in actor_sources.items():
 for id in ids:assert id in sources,id
 summaries=[k for k in sources if k.startswith(c+'/summaries/')]
 gm=[k for k,v in sources.items() if v['campaign']==c and v['label']=='gm_plans_and_constraints']
 for i in range(10):
  actorid=ids[i%3];actor=actors[c][i%3]
  extras=summaries if i<6 or not gm else gm
  extra=extras[min(len(extras)-1,int(i/10*len(extras)))]
  items=[dict(source=actorid,label=sources[actorid]['label'],text=excerpt(sources[actorid]['text']))]
  if extra!=actorid:items.append(dict(source=extra,label=sources[extra]['label'],text=excerpt(sources[extra]['text'],limit=900)))
  if c=='out-of-the-abyss' and i%3==0:items.append(dict(source=c+'/voice/vizeran_voice.md',label='character_guidance',text=excerpt(sources[c+'/voice/vizeran_voice.md']['text'],limit=450)))
  kind='fact' if i<4 else 'boundary' if i<6 else 'roleplay' if i<8 else 'hypothesis'
  bundles.append(dict(id=f'{c}-{i:02}',campaign=c,actor=actor,eval_kind=kind,sources=items))
(p/'bundles.json').write_text(json.dumps(bundles,indent=2,ensure_ascii=False))
print('Saved',len(bundles),'bundles')
