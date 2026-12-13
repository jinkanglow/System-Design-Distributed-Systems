import pathlib,sys,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'runtime'))
from accelerate import index,parallel,cached
class AccelerationTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.base=pathlib.Path(self.tmp.name); self.root=self.base/'repo'; self.root.mkdir(); (self.root/'a.py').write_text('import os\n')
 def test_incremental(self):
  p=self.base/'index.json'; self.assertEqual(index(self.root,p)['parsed'],1); self.assertEqual(index(self.root,p)['parsed'],0); (self.root/'a.py').write_text('import sys\n'); self.assertEqual(index(self.root,p)['files']['a.py']['imports'],['sys']); (self.root/'a.py').unlink(); self.assertEqual(index(self.root,p)['deleted'],['a.py'])
 def test_cache(self):
  args=(self.root,self.base/'cache',[sys.executable,'-c','print(1)'],'env1'); self.assertEqual(cached(*args)['cache'],'miss'); self.assertEqual(cached(*args)['cache'],'hit'); (self.root/'a.py').write_text('x=1'); self.assertEqual(cached(*args)['cache'],'miss')
 def test_parallel(self):
  tasks=[{'id':'a','read_only':True,'argv':[sys.executable,'-c','raise SystemExit(1)']},{'id':'b','read_only':True,'argv':[sys.executable,'-c','print(2)']},{'id':'c','read_only':True,'depends':['a'],'argv':[sys.executable,'-c','print(3)']}]; r=parallel(self.root,tasks); self.assertEqual(r['b']['exit'],0); self.assertEqual(r['c']['status'],'blocked')
 def test_reject_write(self):
  with self.assertRaises(ValueError): parallel(self.root,[{'id':'a','argv':['x']}])
 def test_cycle(self):
  with self.assertRaises(ValueError): parallel(self.root,[{'id':'a','read_only':True,'depends':['a'],'argv':['x']}])
