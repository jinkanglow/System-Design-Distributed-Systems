import unittest,tempfile,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'runtime'))
import collaborate as c
class Collaboration(unittest.TestCase):
 def test_conflicts(self):
  t=[{'id':'a','writes':['a.py']},{'id':'b','writes':['b.py']}];self.assertTrue(c.plan(t,[('a.py','b.py')])['conflicts']);self.assertFalse(c.plan(t,[])['conflicts'])
 def test_real_git(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=pathlib.Path(tmp);r=p/'repo';r.mkdir();c.git(r,'init');(r/'a').write_text('0');(r/'b').write_text('0');c.git(r,'add','.');c.git(r,'-c','user.name=T','-c','user.email=t@t.invalid','commit','-m','base')
   tasks=[{'id':f,'writes':[f],'argv':[sys.executable,'-c',f"open('{f}','w').write('1')"]} for f in ['a','b']];check=[sys.executable,'-c',"assert open('a').read()==open('b').read()=='1'"]
   out=c.run(r,p/'state',tasks,[],[check],[check]);self.assertEqual(out['status'],'verified_candidate_not_merged',out);self.assertEqual((r/'a').read_text(),'0')
   out=c.run(r,p/'bad',tasks,[],[[sys.executable,'-c','raise SystemExit(1)']],[check]);self.assertEqual(out['status'],'blocked');self.assertNotIn('candidate_commit',out)
