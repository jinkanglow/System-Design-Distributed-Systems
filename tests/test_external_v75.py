import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from external_qualification import public_task,predictions
class External(unittest.TestCase):
 def test_projection(self):
  row=dict(instance_id='example',repo='owner/repo',base_commit='a'*40,problem_statement='issue',patch='secret',test_patch='secret')
  self.assertEqual(set(public_task(row)),{'instance_id','repo','base_commit','problem_statement'})
  self.assertEqual(predictions(row,'fix','model')['model_patch'],'fix')
 def test_bad_commit(self):
  with self.assertRaises(ValueError):public_task(dict(repo='owner/repo',base_commit='HEAD'))
