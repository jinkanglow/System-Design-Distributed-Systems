import unittest,tempfile,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'runtime'))
import semantic as s
class Semantic(unittest.TestCase):
 def test_native_capture_impact_binding(self):
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t);r=p/'repo';r.mkdir();(r/'a.py').write_text('from b import f\ndef g(): return f()\n');(r/'b.py').write_text('def f(): return 1\n');(r/'x.ts').write_text('export function x(){return 1;}\n')
   old=s.capture(r,p/'old',['py','ts']);self.assertTrue(old['profiles']['py']['raw-facts']['calls'][0]['target']);self.assertTrue(old['profiles']['ts']['raw-facts']['functions'])
   b=s.bind(r,old,'DDIA-001','b.py',1,'state','invariant','test');self.assertIn('candidate',b['status'])
   (r/'b.py').write_text('def f(): return 2\n');new=s.capture(r,p/'new',['py','ts']);d=s.impact(old,new);self.assertEqual(d['affected_candidates'],['a.py','b.py']);self.assertTrue(s.select(d,{'a.py':['test_a']},'high')['full_regression_required'])
   with self.assertRaises(ValueError):s.bind(r,old,'DDIA-001','b.py',1,'state','invariant','test')
 def test_removed_edge(self):
  old={'files':{'a':'1','b':'1'},'profiles':{'py':{'raw-facts':{'imports':[{'from':'a','to':'b','resolved':True}]}}}};new={'files':{'a':'1'},'profiles':{'py':{'raw-facts':{}}}};self.assertEqual(s.impact(old,new)['affected_candidates'],['a','b'])
