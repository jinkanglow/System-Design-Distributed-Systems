"""Evidence pipeline: reproduce RED, apply reference patch, verify GREEN, archive outputs."""
import subprocess,sys,tempfile,shutil,json,hashlib,datetime,os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def execute(cmd,cwd):
 p=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=45)
 return {'command':cmd,'exit_code':p.returncode,'stdout':p.stdout[-12000:],'stderr':p.stderr[-12000:]}
def main():
 with tempfile.TemporaryDirectory() as tmp:
  w=Path(tmp);shutil.copy2(ROOT/'ledger.py',w/'ledger.py');shutil.copy2(ROOT/'test_contract.py',w/'test_contract.py');shutil.copy2(ROOT/'repair.py',w/'repair.py')
  before=execute([sys.executable,'-m','unittest','test_contract','-v'],w)
  repair=execute([sys.executable,'repair.py'],w)
  after=execute([sys.executable,'-m','unittest','test_contract','-v'],w)
  report={'fixture':'synthetic SQLite ledger, NOT an external real repository','mechanisms':['DDIA-010','DDIA-012','DDIA-018'],'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline_sha256':hashlib.sha256((ROOT/'ledger.py').read_bytes()).hexdigest(),'patched_sha256':hashlib.sha256((w/'ledger.py').read_bytes()).hexdigest(),'before':before,'patch':repair,'after':after,'qualified_fixture':before['exit_code']!=0 and repair['exit_code']==0 and after['exit_code']==0,'real_repository_qualified':False}
  out=ROOT/'evidence'/'sqlite-ledger.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,indent=2))
  print(json.dumps({'evidence':str(out),'before_exit':before['exit_code'],'after_exit':after['exit_code'],'fixture_qualified':report['qualified_fixture']},indent=2))
  return 0 if report['qualified_fixture'] else 1
if __name__=='__main__':raise SystemExit(main())
