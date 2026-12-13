"""Run pre/post external repository checks and archive evidence. No automatic code modifications."""
import argparse,subprocess,hashlib,json,datetime,shlex,sys
from pathlib import Path

def run(command,repo,timeout):
    try:
        p=subprocess.run(shlex.split(command),cwd=repo,capture_output=True,text=True,timeout=timeout)
        return {'command':command,'exit_code':p.returncode,'stdout':p.stdout[-16000:],'stderr':p.stderr[-16000:]}
    except (OSError,subprocess.TimeoutExpired) as e:
        return {'command':command,'exit_code':None,'error':str(e)}

def main():
    ap=argparse.ArgumentParser(description='Evidence collector for a user-supplied repository. Commands are executed as supplied; use an isolated clone.')
    ap.add_argument('--repo',required=True)
    ap.add_argument('--mechanism',required=True)
    ap.add_argument('--reproduce',required=True,help='Command that should fail before repair')
    ap.add_argument('--regression',required=True,help='Command that should pass before and after repair')
    ap.add_argument('--phase',choices=['before','after'],required=True)
    ap.add_argument('--output',required=True)
    ap.add_argument('--timeout',type=int,default=120)
    a=ap.parse_args();repo=Path(a.repo).resolve()
    if not repo.is_dir():ap.error('repo must exist')
    ids={x['id'] for x in json.loads((Path(__file__).resolve().parents[1]/'knowledge/qualification/qualification-records.json').read_text())}
    if a.mechanism not in ids:ap.error('unknown mechanism')
    revision=run('git rev-parse HEAD',repo,10)
    diff=run('git diff --binary',repo,10)
    reproduction=run(a.reproduce,repo,a.timeout)
    regression=run(a.regression,repo,a.timeout)
    result={'mechanism_id':a.mechanism,'repository':str(repo),'phase':a.phase,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'git_revision':revision,'git_diff_sha256':hashlib.sha256(diff.get('stdout','').encode()).hexdigest(),'reproduction':reproduction,'regression':regression,'gate_passed':(reproduction['exit_code']!=0 if a.phase=='before' else reproduction['exit_code']==0) and regression['exit_code']==0,'real_repository_verified':False,'note':'Evidence capture only. Requires independent review of real-repository provenance and test validity.'}
    out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2,ensure_ascii=False))
    print(json.dumps({'output':str(out),'gate_passed':result['gate_passed'],'phase':a.phase}))
    return 0 if result['gate_passed'] else 1
if __name__=='__main__':raise SystemExit(main())
