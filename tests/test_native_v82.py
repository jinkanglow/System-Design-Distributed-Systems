import unittest,sys,tempfile,pathlib,json,shutil,subprocess,os
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'runtime'))
import native
class NativeIntegration(unittest.TestCase):
 def test_archive_inventory(self):
  self.assertEqual(len(native.manifest()),5)
  self.assertTrue(all(r['verified'] for r in native.audit().values()))
 def test_overlay_hook(self):
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t)/'plugins'; r=native.install(p)
   self.assertIn('Unified Engineering Runtime', (p/'superpowers/skills/verification-before-completion/SKILL.md').read_text())
   if shutil.which('bash'):
    out=subprocess.check_output(['bash',str(p/'superpowers/hooks/session-start')],env={**os.environ,'CLAUDE_PLUGIN_ROOT':r['superpowers']},text=True)
    self.assertIn('Unified Engineering Runtime',str(json.loads(out)))
 def test_native_discovery_cache_and_change(self):
  if not shutil.which('node'): self.skipTest('Node required')
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t); repo=p/'repo';repo.mkdir(); f=repo/'a.py';f.write_text('def f(): return 1\n')
   x=native.stage('discover',repo,p/'state');self.assertEqual(x['report']['status'],'ok');self.assertEqual(x['archify']['cache'],'miss')
   y=native.stage('discover',repo,p/'state');self.assertEqual(y['archify']['cache'],'hit');self.assertEqual(y['index']['parsed'],0)
   f.write_text('def f(): return 2\n');z=native.stage('discover',repo,p/'state');self.assertEqual(z['archify']['cache'],'miss');self.assertEqual(z['index']['parsed'],1)
 def test_parallel_and_fresh(self):
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t);repo=p/'repo';repo.mkdir();state=p/'state';cmd=[sys.executable,'-c','print(1)']
   r=native.stage('parallel',repo,state,tasks=[{'id':'a','argv':cmd,'read_only':True},{'id':'b','argv':cmd,'read_only':True}]);self.assertEqual([r[k]['exit'] for k in ('a','b')],[0,0])
   self.assertTrue(native.stage('verify',repo,state,argv=cmd)['passed']);self.assertFalse(native.stage('verify',repo,state,argv=[sys.executable,'-c','raise SystemExit(1)'])['passed'])
