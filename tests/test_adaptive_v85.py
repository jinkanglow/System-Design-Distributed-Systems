import unittest,tempfile,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'runtime'))
import adaptive as a
import collaborate as c
class Adaptive(unittest.TestCase):
 def test_budget(self):
  self.assertEqual(a.budget('high',8,8),1);self.assertEqual(a.budget('low',8,8),4)
 def test_waves(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=pathlib.Path(tmp);r=p/'repo';r.mkdir();c.git(r,'init');(r/'a').write_text('0');c.git(r,'add','.');c.git(r,'-c','user.name=T','-c','user.email=t@t.invalid','commit','-m','base')
   tasks=[{'id':'a','writes':['a'],'argv':[sys.executable,'-c',"open('a','w').write('1')"]},{'id':'b','depends':['a'],'writes':['a'],'argv':[sys.executable,'-c',"assert open('a').read()=='1';open('a','w').write('2')"]}];check=[sys.executable,'-c',"assert open('a').read() in ('1','2')"]
   out=a.run(r,p/'state',tasks,[],[check],[check],'test');self.assertEqual(out['status'],'verified_candidate_not_merged',out);self.assertEqual(len(out['waves']),2);self.assertEqual(out['waves'][1]['base'],out['waves'][0]['result']['candidate_commit']);self.assertEqual((r/'a').read_text(),'0');self.assertEqual(c.git(r,'show',out['candidate_commit']+':a'),'2')
