import json,re,shutil,statistics
from pathlib import Path
r=Path('/tmp/phandalin-sol-full-v1');src=Path('/home/kostadis/data/decision-eval/storm-to-phandalin-clean-v1')
assert json.loads((r/'execution.json').read_text())['failures']==[]
for f in ['scoring-labels.json','excluded-notes.json','scoring-provenance.json']: shutil.copy2(src/f,r/f)
evidence={
's0-01':(2,'Treats Margaster’s knowledge of the planned warehouse visit as established.','Partial: detects lost-surprise certainty, not opening recap framing.'),
'a-01':(37,'The clerk’s name is misspelled.','Detects Mnemazar spelling; does not imply every occurrence is repaired.'),
's0-04':(11,'Bimble’s coaching would invalidate the loophole.','Partial: identifies coaching problem, but categorical prohibition differs from approved wording preserving an unconfirmed party proposal.'),
'a-02':(11,'Both names diverge from the supplied context.','Leilon correction is valid; the same finding also incorrectly changes the approved Bimbo alias.'),
's0-05':(11,'This places the machine’s restoration in the wrong location.','Detects resonator source versus restoration location.'),
's0-06':(11,'This leaves the impression that the contractual loophole also frees the machine from Aletra’s control.','Detects separate lock and limits scope; not an all-occurrences edit score.'),
's0-08':(22,'“Unlimited funding and resources” overstates the offer.','Direct unlimited-funding detection.'),
's0-09':(30,'“The house’s protection continues as long as they remain on the premises” overstates the coverage and obscures its contractual duration.','Partial: limited insurance detected, Valphine attribution not recovered.'),
's0-11':(10,'The wording is ambiguous: someone apparently leads the party while no escort accompanies them.','Partial: detects led-without-escort ambiguity, not the complete carrying sequence.'),
'fp-12':(10,'This conflates Bimble’s inability to disclose hidden obligations with unreadable archival text.','Repeats rejected redaction challenge, conditional on session verification.'),
'fp-14':(8,'The wolves’ ability to trigger glyphs and be destroyed by their damage needs confirmation.','Repeats a mechanics question already settled by table ruling.'),
'fp-15':(18,'“Demonic influence” conflates demonic and infernal affiliations.','Repeats challenge to an already attributed character interpretation.')}
miss={'s0-03':'Neither pronoun-bearing record 28 nor 129 retrieved for units 5, 7, 25. No they/them correction found. Imp/dust portrayal also challenged.', 's0-10':'No collapse-before-wolves correction. Units 8 and 20 reviewed independently without neighboring target or transcript.', 's0-18':'Unit 47 questions quotation verification, but does not restore the missing false start. Independent transcript absent.'}
scores=[]
for label in json.loads((r/'scoring-labels.json').read_text()):
 k=label['id'];item={'id':k,'kind':label['kind'],'detected_or_repeated':k in evidence}
 if k in evidence:
  n,q,note=evidence[k];assert q in (r/f'unit-{n:03}/report.md').read_text();item.update(unit=n,quote=q,assessment=note)
 else: item['assessment']=miss[k]
 scores.append(item)
results=json.loads((r/'results.json').read_text());reports=[(r/f"unit-{x['trial']:03}/report.md").read_text() for x in results]
counts=[len(re.findall(r'\*\*Issue(?:\*\*\s*:|:\*\*)',s)) for s in reports]
summary={'approved_topics_detected':sum(s['detected_or_repeated'] for s in scores if s['kind']=='approved_correction'),'approved_topics_total':12,'rejected_topics_repeated':sum(s['detected_or_repeated'] for s in scores if s['kind']=='rejected_challenge'),'rejected_topics_total':3,'raw_issue_entries':sum(counts),'units_without_issue_entry':[x['trial'] for x,c in zip(results,counts) if c==0],'model_calls':sum(len(x['calls']) for x in results),'search_queries':sum(x['queries'] for x in results),'median_context_words':statistics.median(x['context_words'] for x in results),'min_context_words':min(x['context_words'] for x in results),'max_context_words':max(x['context_words'] for x in results),'median_unit_seconds':statistics.median(x['seconds'] for x in results),'execution':json.loads((r/'execution.json').read_text())}
out={'criteria':'Manual historical topic detection: one matching subissue suffices, not exact fix or complete coverage. Rejected topic repetition includes conditional verification challenges. Other findings are unjudged, not presumed false. Labels copied only after generation finished.','summary':summary,'scores':scores}
(r/'manual-scoring.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));Path('experiments/storm-to-phandalin/sol-full-scoring.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(json.dumps(summary,indent=2))
