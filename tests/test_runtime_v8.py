import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'runtime'))
import runtime
class RuntimeTests(unittest.TestCase):
 def test_high_risk_escalates(self): self.assertEqual(runtime.plan('payment transaction','low')['mode'],'deep')
 def test_fast(self): self.assertEqual(runtime.plan('rename label','low')['mode'],'fast')
 def test_invalid_commit(self):
  with self.assertRaises(ValueError): runtime.fetch('superpowers','main')
 def test_inventory(self): self.assertEqual(set(runtime.inventory()),set(runtime.REPOS))
 def test_unverified(self): self.assertTrue(all(x['status']=='source-review-required' for x in runtime.plan('transaction','high')['mechanisms']))
