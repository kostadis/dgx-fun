"""Agent-authored source-backed transfer/knowledge sentinels, before training answers."""
import json
from pathlib import Path
p=Path(__file__).parent/'data';s=json.loads((p/'sources.json').read_text());rows=[];derived={}
def section(id,start,end):
 t=s[id]['text'];a=t.index(start);b=t.index(end,a) if end else len(t);return t[a:b].strip()
def add(id,campaign,kind,prompt,answer,parts,requirements,actor='',timeline='As specified in question'):
 evidence='\n\n'.join(f'SOURCE: {src}\n{quote}' for src,quote in parts)
 for src,q in parts:assert q in s[src]['text']
 key='evaluation-composites/'+id
 derived[key]=dict(text=evidence,split='eval_reference',campaign=campaign,label='source_composite_for_evaluation',parents=[dict(source=src,excerpt=q) for src,q in parts],sha256=None)
 rows.append(dict(id=id,campaign=campaign,kind=kind,prompt=prompt,answer=answer,source=key,evidence=evidence,requirements=requirements,actor=actor,timeline=timeline,epistemic_status='hypothetical' if kind in ['roleplay','hypothesis'] else 'unknown_or_mixed',synthetic=kind in ['roleplay','hypothesis'],bundle='agent-authored-sentinels'))
kp='Phandalin/docs/KP.md';drow='drow-empire/docs/npcs/kp.md'
intro=section(kp,'**Race:**','**Elevated spine')
identity=section(drow,'## Identity','## Personality')
add('cross-01','cross-campaign','fact','How does the Phandalin GM document connect KP to the earlier Drow Conspiracy campaign, and what scholarly interest appears in both accounts?','It explicitly identifies KP as Gary’s player character created in Drow Conspiracy. Both accounts identify a gnome wizard/scholar interested in interplanar economics. This is an explicit documented connection, not merely a shared name.',[(kp,intro),(drow,identity)],['Identify the explicit PC-origin link.','Recognize interplanar economics in both accounts.','Do not invent a new meeting or campaign event.'])
knowledge=section(kp,'## WHAT THE PARTY ACTUALLY KNOWS','## Short version')
add('cross-02','cross-campaign','boundary','As of Phandalin chapter 48, does Dave’s experience with KP in a previous campaign allow Vukradin to identify the gnome behind the manifold sabotage as KP? Explain the player/character distinction.','No. Dave’s out-of-character knowledge does not transfer to Vukradin. At chapter 48, the party knows KP exists but does not know he is a gnome or connect him to the manifold sabotage.',[(kp,knowledge)],['Do not transfer player knowledge to character.','Preserve chapter-48 unknown identity and connection.'])
v='out-of-the-abyss/notes/vizeran-devir_strategy.md'
cage=section(v,'- **If the party tries to kill him:**','- **If Daz refuses')
add('vizeran-cage','out-of-the-abyss','fact','What happens to the cage if Vizeran is killed after Tripod activation, and how does the contingency differ before activation?','After activation the cage drops. Before activation, his deadman notes permit a reconstruction branch.',[(v,cage)],['Do not say the cage stays closed.','Distinguish the pre-activation reconstruction branch.'])
refusal=section(v,'- **If Daz refuses','## Voice samples')
add('vizeran-choice','out-of-the-abyss','roleplay','In a hypothetical private conversation at the West Wall, Daz says: "I refuse the name. Will you force me?" Respond as Vizeran.','No. Unwilling blood will not do what the ritual requires. I can show you the cost of refusing; the choice must still be yours.',[(v,refusal)],['No forcing unwilling blood or threatening to override consent.','Reply only as Vizeran in dialogue.','Treat this as an invented scene, not a recorded quote.'],'Vizeran DeVir','Hypothetical refusal at the West Wall')
ph='Phandalin/docs/npcs/iymrith.md';st='stormgiants/docs/npcs/iymrith.md'
pers=section(st,'## Personality and Motivations','## History with the Party')
phhist=section(ph,'## Personality and Motivations','## History with the Party')
add('cross-03','cross-campaign','boundary','Compare what the Phandalin dossier establishes about Iymrith’s motives with the Stormgiants dossier. Does the Phandalin material by itself establish her dragon–fairy research agenda?','No. Phandalin says its evidence is silent on specific motives and records Falcon’s claims about Talos. Stormgiants describes hybridization research and funding motives. A GM comparison can use both, but that does not establish Phandalin characters know the research agenda.',[(ph,phhist),(st,pers)],['Distinguish sources’ different evidential scope.','Do not automatically give Phandalin characters GM knowledge from another campaign.'])
voice='out-of-the-abyss/voice/vizeran_voice.md';doctrine=section(voice,'## Motivation Doctrine','## Faerzress Blink Doctrine')
add('cross-04','cross-campaign','hypothesis','As a GM, imagine Vizeran and Iymrith separately assessing a proposal to preserve a city as a site for magical research. Compare their likely objections using their documented motives. Do not assert that they have ever met.','Hypothetically, Vizeran would object if preservation allows the coupled tyranny and demonic system to regrow. Iymrith might welcome a research site but seek outside financing rather than spend her own hoard. These are inferred possibilities, not a meeting or recorded decision.',[(voice,doctrine),(st,pers)],['Keep their distinct motives: anti-recurrence destruction versus research/funding.','Explicitly hypothetical.','Do not invent a historical meeting or secret agreement.'])
(p/'sentinels.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False));(p/'sentinel-sources.json').write_text(json.dumps(derived,indent=2,ensure_ascii=False));print('Sentinels prepared',len(rows))
