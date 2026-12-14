import unittest
from corpus import eligible, label
class Checks(unittest.TestCase):
 def test_no_pipeline_drafts(self):
  for p in ['docs/npcs/evidence/foo.md','docs/summary_native/a.md','summaries/a/scene_extractions/x.md','notes/npc_agent/vizeran/answer.md','CLAUDE.md']:
   self.assertFalse(eligible(p))
 def test_sources(self):
  for p in ['summaries/001/session-summary.md','docs/npcs/vizeran.md','voice/vizeran_voice.md','docs/canon_guardrails.md','notes/vizeran-devir_strategy.md']:self.assertTrue(eligible(p))
 def test_plan_not_history(self):self.assertEqual(label('notes/vizeran-devir_strategy.md'),'gm_plans_and_constraints')
 def test_voice_not_events(self):self.assertEqual(label('voice/vizeran_voice.md'),'character_guidance')
 def test_summary_not_plan(self):self.assertEqual(label('summaries/001/session-summary.md'),'played_history_including_reports')

from data_checks import align_quote
from checks import validate,assistant_labels,output_keys
class Integrity(unittest.TestCase):
 def test_source_span_restored(self):
  source='The heroes accept the quest and agree not to steal anything. They take Cassyt along as a guide.\n\nWhistler ponders theft despite his promise.'
  self.assertEqual(align_quote(source.replace('along ',''),source),source)
 def test_invented_quote_not_accepted(self):
  source='Vizeran does not know the answer.'
  self.assertNotIn(align_quote('Vizeran knows that Lolth did it.',source),source)
 def test_typography_restored(self):self.assertEqual(align_quote("Bayard's honour",'Bayard’s honour'),'Bayard’s honour')
 def test_prompt_leak_rejected(self):
  r=dict(prompt='Same question',source='x',evidence='source text')
  with self.assertRaises(ValueError):validate([r],[r],{'x':dict(text='source text',split='train')})
 def test_mask_excludes_prefix(self):self.assertEqual(assistant_labels([1,2],[1,2,3]),[-100,-100,3])
 def test_duplicate_output_rejected(self):
  r=dict(id='x',context=True)
  with self.assertRaises(ValueError):output_keys([r,r],{('x',True)})

class ReviewRegressions(unittest.TestCase):
 def test_conflicting_generated_family_excluded(self):
  self.assertFalse(eligible('docs/zariel_agent_iymrith_transformation_strategy_opus_abyss.md'))
 def test_compose_is_idempotent(self):
  from data_checks import compose_eval
  base=[{'id':'a'}];extra=[{'id':'b'}]
  self.assertEqual(compose_eval(compose_eval(base,extra),extra),[{'id':'a'},{'id':'b'}])

class DuplicateReview(unittest.TestCase):
 def test_near_question_rejected(self):
  from data_checks import remove_near_duplicates
  a=dict(id='a',campaign='c',kind='fact',prompt='What aliases does Iymrith use in the court?')
  b=dict(a,id='b',prompt='In the court, what aliases did Iymrith use?')
  kept,bad=remove_near_duplicates([a,b]);self.assertEqual(len(kept),1);self.assertEqual(bad[0]['similar_to'],'a')

class PartialBatch(unittest.TestCase):
 def test_missing_fact_does_not_discard_other_kinds(self):
  from data_checks import available_slot
  kinds=['fact']*6+['boundary']*2+['roleplay']*2+['hypothesis']*2
  accepted={i:None for i in [0,1,2,3,4]}
  self.assertEqual(available_slot('boundary',kinds,accepted),6)
  self.assertEqual(available_slot('fact',kinds,accepted),5)
  self.assertIsNone(available_slot('unknown',kinds,accepted))
if __name__=='__main__':unittest.main()
