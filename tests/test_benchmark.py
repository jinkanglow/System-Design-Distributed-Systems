import json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class BenchmarkTests(unittest.TestCase):
 def test_dry_run(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'r.json'
   x=subprocess.run([sys.executable,str(ROOT/'benchmark/runner.py'),'--dry-run','--output',str(p)],capture_output=True,text=True)
   self.assertEqual(x.returncode,0,x.stderr)
   v=json.loads(p.read_text());self.assertEqual(v['status'],'DRY_RUN_ONLY')
   self.assertEqual(v['records'][0]['pre_fix_hidden'],'FAIL_EXPECTED')
 def test_hidden_not_agent_visible(self):
  x=(ROOT/'benchmark/runner.py').read_text()
  self.assertIn("ignore_patterns('test_hidden.py'",x)
 def test_manifest(self):
  tasks=json.loads((ROOT/'benchmark/tasks.json').read_text())['tasks']
  self.assertTrue(tasks);self.assertEqual(tasks[0]['kind'],'synthetic_injected_defect')
if __name__=='__main__':unittest.main()
