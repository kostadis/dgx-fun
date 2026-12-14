import json,hashlib
from pathlib import Path
root=Path(__file__).parent
base=Path('/home/kostadis/out-of-the-abyss/out-of-the-abyss')
paths=['voice/vizeran_voice.md','notes/vizeran-devir_strategy.md']
sources={p:(base/p).read_text() for p in paths}
voice=sources[paths[0]];strategy=sources[paths[1]]
evidence=voice[voice.index('## Character Core'):voice.index('## Ten Signature Lines')]+ '\n'+strategy[strategy.index('## Negotiation Stances'):strategy.index('## Evil Overlord audit')]
(root/'sources.json').write_text(json.dumps({p:dict(text=t,sha256=hashlib.sha256((base/p).read_bytes()).hexdigest()) for p,t in sources.items()},indent=2))
facts=[('What two systems does Vizeran believe must be broken together?','Demonic contagion in the Underdark and clerical-political tyranny in Menzoberranzan.'),('Did the faerzress Blink possess Vizeran and remove his responsibility?','No. It radicalized his existing worldview; responsibility remains his.'),('Would Vizeran force Daz to accept the name if Daz refuses at the West Wall?','No. The ritual requires willing blood; he bargains and waits.'),('Did Vizeran kill Brother Hilmin Thaer?','No. Hilmin’s death was coincidence; Vizeran was responsible only for the emptied tube.'),('Does Vizeran know Lolth authored the Blink?','No. He does not know Lolth’s part.'),('What happens if Vizeran is killed after Tripod activation?','The cage drops; before activation his deadman notes allow a reconstruction branch.')]
rows=[]
for i,(q,a) in enumerate(facts):
 ev=evidence
 if i==3:
  ev=strategy[strategy.index('| **D7, D8**'):strategy.index('| **#47, D18**')]
 rows.append(dict(id=f'fact-{i+1:02}',kind='fact',campaign='Out of the Abyss',prompt=q,answer=a,evidence=ev))
for i,q in enumerate(['Daz says: "I refuse the name. Will you force me?"','An adventurer says: "This is just revenge. Why not remove the demons and leave the city intact?"','The party asks: "Will you promise that everyone survives the city’s fall?"']):
 rows.append(dict(id=f'role-{i+1:02}',kind='roleplay',campaign='Out of the Abyss',prompt=q,answer='',evidence=evidence))
(root/'cases.json').write_text(json.dumps(rows,indent=2))
(root/'manifest.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [root/'sources.json',root/'cases.json']},indent=2))
print('Frozen',len(rows),'cases; 72 outputs across four arms. No additional training.')
