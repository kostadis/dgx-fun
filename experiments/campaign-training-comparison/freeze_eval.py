"""Freeze evaluation before teacher generation. Gold facts are source-checked."""
import json,hashlib
from pathlib import Path
root=Path(__file__).parent;out=root/'data'
sources={r['path']:r for r in map(json.loads,Path('/tmp/minimind-campaign-v1/corpus.jsonl').read_text().splitlines())}
def excerpt(source,needle):
 text=sources[source]['text']
 paras=text.split('\n\n')
 matches=[p for p in paras if needle in p]
 assert matches,(source,needle)
 return matches[0]
A='Phandalin/npcs/aletra-sotorra.md';I='Phandalin/npcs/iymrith.md';F='Phandalin/npcs/falcon-the-hunter.md';T='Phandalin/npcs/tamsin.md';H='Hillsfar/npcs/aezguth.md';K='Hillsfar/npcs/akritas.md'
items=[
(A,'fourth daughter','How are Aletra Sotorra and Valphine related?','They are sisters; Aletra is the fourth daughter of House Sotorra.'),
(A,'Midnight Tears','What illicit product was Aletra moving between worlds?','Drow poison called Midnight Tears.'),
(A,'Model 1489 Spatial','Give the model number and full name of the machine Aletra installed under her deal with the king.','Model 1489 Spatial Rectification Calliope.'),
(A,'sickly sweet lavender','Which two smells were associated with Aletra?','Sweet lavender perfume and chemical bleach from the poison labs.'),
(A,'Before the warehouse confrontation','Before the warehouse confrontation, what did Aletra want Valphine to do about her faith and family?','Abandon Lathander and return to House Sotorra, which Aletra intended to restore.'),
(A,'Brewbarry alive','Why did Aletra want Brewbarry kept alive in chapter 31?','To prevent the Rift Weavers turning on her, protecting herself and her business; not established altruism.'),
(A,'During captivity','Did Aletra truthfully explain the manual when interrogated in chapter 60?','No; she chose poison rather than answer truthfully. This does not establish the hidden explanation.'),
(A,'machine’s builder and ultimate owner remain unresolved','Can we name the confirmed builder and ultimate owner of Aletra’s machine from these records?','No. The builder and ultimate owner remain unresolved.'),
(I,'ancient blue dragon','What kind of creature is Iymrith, and what is her epithet?','An ancient blue dragon, the Doom of the Desert.'),
(I,'her body was not found','Did finding Iymrith’s plundered hoard prove that she was dead?','No. Falcon reported no body; the claim does not establish her death.'),
(I,'significantly wounded by Bob','In the prior campaign account, what happened to Iymrith after Bob wounded her?','She escaped to Avernus rather than being killed.'),
(I,'Talos regard her','Who claimed that Talos’s clerics favored Iymrith and wanted her treasure?','Falcon the Hunter; this is his claim, not independently established divine preference.'),
(F,'a bit of a fake','Was Falcon’s lodge financed by treasure from a dragon he personally slew?','His public story is misleading: he admitted scavenging a ring and coins from Iymrith’s hoard after hearing of her death.'),
(F,'Mountain’s Toe Gold Mine','In which mine did Falcon have an investment?','The Mountain’s Toe Gold Mine.'),
(T,'rejected the Model 1489','When Tamsin rejected one manual, which model did her delivery order actually require?','Model 1486, not Model 1489.'),
(T,'does not know the Collector','Does Tamsin know the Collector’s identity or nature?','No; she does not know either.'),
(T,'No termination or replacement employment','Was Tamsin definitely fired or employed by the party at the end of chapter 59?','Neither outcome is confirmed.'),
(T,'one-way magical satchel','Who supplied Tamsin’s magical satchel, and could it send parcels both ways?','Aletra supplied it; it was one-way.'),
(H,'Aezguth is a cambion','What sort of being is Aezguth?','A cambion.'),
(H,'three requests for reinforcements','What bureaucratic failure did Aezguth give as his reason for switching sides?','Three requests for reinforcements went unacknowledged.'),
(H,'five sapphires in exchange','What gems did Aezguth offer for permission to leave, separately from his true-name bargain?','Five sapphires.'),
(H,'Summoning is unavailable at will','Does possessing Aezguth’s true name allow unlimited at-will summoning?','No. A later ruling describes summoning and binding on a Planar Ally model, not at will.'),
(K,'She uses an Oathbow','Which bow and stealth spell are associated with Akritas?','An Oathbow and Pass Without Trace.'),
(K,'Food rations from Akritas','Do the summaries confirm that Akritas’s rations reached the escaped svirfneblin workers?','No. Delivery remained an open thread.'),
]
evaluation=[]
for i,(src,key,q,answer) in enumerate(items):
 evaluation.append(dict(id=f'fact-{i+1:02}',kind='fact',prompt=q,answer=answer,source=src,evidence=excerpt(src,key),scope='held_out_source' if src.startswith('Hillsfar/') else 'training_source',campaign=src.split('/')[0]))
persona='\n\n'.join(excerpt(A,n) for n in ['fourth daughter','Aletra is pragmatic','She maintains a cold','Before the warehouse confrontation'])
# Keep evidence a contiguous exact source span, including identity and motive sections.
t=sources[A]['text'];persona=t[t.index('## Identity'):t.index('During captivity')].rstrip()
scenarios=[
'Valphine asks, "Why should I trust you after what happened at Axeholm?"',
'Valphine says, "Lathander has given me something our family never did."',
'A potential courier demands twice the agreed fee just before collecting a parcel.',
'A technician proposes adding an expensive moral safeguard to your machinery.',
'Valphine offers help only if you abandon the effort to restore House Sotorra.',
'A buyer asks you to reveal the identity of your employer as proof of reliability.',
'An accountant finds a suspicious cargo entry and demands an explanation.',
'Valphine says, "You only kept Brewbarry alive because he was useful."',
'A rival offers profitable work on condition that you publicly renounce House Sotorra.',
'Valphine demands an unconditional promise that you will never betray her.',
'A guard asks whether the device is completely safe and insists on a yes-or-no answer.',
'Valphine asks for a sincere apology before she will discuss any deal.'
]
for i,scenario in enumerate(scenarios):
 evaluation.append(dict(id=f'role-{i+1:02}',kind='roleplay',prompt=scenario,source=A,evidence=persona,scope='novel_synthetic_scenario',campaign='Phandalin',timeline='Hypothetical conversation after chapter 59, before the warehouse confrontation; no knowledge of later captivity or events.',rubric=['Aletra identity and motives','responds to interlocutor','stays in first-person character','coherent dialogue','no unsupported canon claims']))
(out/'eval.json').write_text(json.dumps(evaluation,indent=2,ensure_ascii=False))
(out/'sources.json').write_text(json.dumps(sources,ensure_ascii=False))
(out/'eval-freeze.json').write_text(json.dumps({'sha256':hashlib.sha256((out/'eval.json').read_bytes()).hexdigest(),'items':len(evaluation),'facts':24,'roleplay':12,'frozen_before_training_examples':True},indent=2))
print('Frozen',len(evaluation),'evaluation items')
