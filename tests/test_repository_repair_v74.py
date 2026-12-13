import json,os,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/repository_repair_v74.py'
FIXTURE=ROOT/'benchmark/fixtures/idempotency'
class RepairWorkflowTests(unittest.TestCase):
 def test_local_git_worktree_with_mock_repair(self):
  with tempfile.TemporaryDirectory() as d:
   d=Path(d);repo=d/'repo';repo.mkdir()
   for name in ['ledger.py','test_existing.py','test_hidden.py']:shutil.copy(FIXTURE/name,repo/name)
   def git(*args):return subprocess.run(['git',*args],cwd=repo,capture_output=True,text=True,check=True)
   git('init','-q');git('-c','user.name=Tester','-c','user.email=test@example.org','add','.');git('-c','user.name=Tester','-c','user.email=test@example.org','commit','-qm','baseline')
   mock=d/'mock_agent.py'
   mock.write_text('import pathlib,sys\np=pathlib.Path(sys.argv[1])/"ledger.py"\ns=p.read_text()\ns=s.replace("conn.execute(\'INSERT INTO payments(request_id, amount) VALUES (?, ?)\', (request_id, amount))", "conn.execute(\'INSERT INTO payments(request_id, amount) SELECT ?, ? WHERE NOT EXISTS (SELECT 1 FROM payments WHERE request_id=?)\', (request_id, amount, request_id))")\np.write_text(s)\n')
   out=d/'result.json'
   cmd=[sys.executable,str(SCRIPT),'--repo',str(repo),'--mechanism','DDIA-010','--reproduce',f'{sys.executable} -m unittest test_hidden -q','--regression',f'{sys.executable} -m unittest test_existing -q','--agent-command',f'{sys.executable} {mock} {{workspace}}','--output',str(out)]
   r=subprocess.run(cmd,capture_output=True,text=True)
   self.assertEqual(r.returncode,0,r.stderr+' '+r.stdout+' '+out.read_text())
   data=json.loads(out.read_text());self.assertTrue(data['before_gate']);self.assertTrue(data['qualification_gate']);self.assertFalse(data['test_files_changed']);self.assertEqual(git('status','--porcelain').stdout,'')
   self.assertFalse(data['real_external_repo_provenance_verified'])
if __name__=='__main__':unittest.main()
