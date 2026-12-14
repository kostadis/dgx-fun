import unittest
from checks import validate, assistant_labels, output_keys
class Checks(unittest.TestCase):
 def setUp(self):
  self.sources={'Phandalin/a.md':{'text':'Aletra is Valphine’s sister.','split':'train'},'Hillsfar/b.md':{'text':'Akritas uses an Oathbow.','split':'validation'}}
  self.train=[dict(prompt='Who is her sister?',answer='Valphine',source='Phandalin/a.md',evidence='Aletra is Valphine’s sister.')]
  self.ev=[dict(prompt='Name Aletra’s sibling.',source='Phandalin/a.md',evidence='Aletra is Valphine’s sister.')]
 def test_valid(self):validate(self.train,self.ev,self.sources)
 def test_source_must_match(self):
  self.train[0]['evidence']='Invented quote'
  with self.assertRaises(ValueError):validate(self.train,self.ev,self.sources)
 def test_hillsfar_excluded(self):
  self.train[0].update(source='Hillsfar/b.md',evidence='Akritas uses an Oathbow.')
  with self.assertRaises(ValueError):validate(self.train,self.ev,self.sources)
 def test_no_eval_prompt_in_training(self):
  self.train[0]['prompt']=self.ev[0]['prompt']
  with self.assertRaises(ValueError):validate(self.train,self.ev,self.sources)
 def test_only_assistant_tokens_supervised(self):
  self.assertEqual(assistant_labels([1,2,3],[1,2,3,8,9]),[-100,-100,-100,8,9])
 def test_template_mismatch_rejected(self):
  with self.assertRaises(ValueError):assistant_labels([1,2],[1,3,4])
 def test_empty_answer_rejected(self):
  with self.assertRaises(ValueError):assistant_labels([1,2],[1,2])
 def test_failed_output_is_accounted_for(self):
  self.assertEqual(output_keys([{'id':'x','context':False,'error':'OOM'}],{('x',False)}),{('x',False)})
 def test_duplicate_output_rejected(self):
  with self.assertRaises(ValueError):output_keys([{'id':'x','context':False}]*2,{('x',False)})
 def test_unknown_output_rejected(self):
  with self.assertRaises(ValueError):output_keys([{'id':'wrong','context':False}],{('x',False)})
if __name__=='__main__':unittest.main()
