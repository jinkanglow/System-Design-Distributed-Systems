"""Run a reproducible before/agent/after qualification in a disposable git worktree.
User supplies trusted commands. Does not assert upstream provenance or independent oracle quality.
"""
import argparse,datetime,hashlib,json,os,shlex,subprocess,tempfile,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def execute(argv,cwd,timeout):
 started=time.monotonic()
 try:
  p=subprocess.run(argv,cwd=cwd,text=True,capture_output=True,timeout=timeout)
  return {'argv':argv,'exit_code':p.returncode,'duration_seconds':round(time.monotonic()-started,3),'stdout':p.stdout[-12000:],'stderr':p.stderr[-12000:]}
 except (OSError,subprocess.TimeoutExpired) as e:return {'argv':argv,'exit_code':None,'duration_seconds':round(time.monotonic()-started,3),'error':str(e)}

def git(args,cwd):
 r=execute(['git',*args],cwd,30)
 if r['exit_code']!=0:raise RuntimeError('git failed: '+str(r))
 return r['stdout'].strip()

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
 p=argparse.ArgumentParser(description='Qualify an agent repair in an isolated worktree, with explicit limits and evidence.')
 for x in ['repo','mechanism','reproduce','regression','output']:p.add_argument('--'+x,required=True)
 p.add_argument('--agent-command',help='Agent command template containing {workspace} and {prompt}; no shell expansion')
 p.add_argument('--prompt',help='Issue text file, copied into evidence')
 p.add_argument('--timeout',type=int,default=120)
 p.add_argument('--agent-timeout',type=int,default=600)
 p.add_argument('--allow-test-changes',action='store_true',help='Only for explicitly approved test maintenance')
 a=p.parse_args();repo=Path(a.repo).resolve();out=Path(a.output).resolve();out.parent.mkdir(parents=True,exist_ok=True)
 cards=json.loads((ROOT/'knowledge/mechanisms/mechanism-cards.json').read_text());ids={x['id'] for x in cards}
 if a.mechanism not in ids:p.error('unknown mechanism')
 if not (repo/'.git').exists() and execute(['git','rev-parse','--is-inside-work-tree'],repo,10)['exit_code']!=0:p.error('not a git repository')
 if git(['status','--porcelain'],repo):p.error('source repo must be clean; commit or stash first')
 revision=git(['rev-parse','HEAD'],repo)
 issue=Path(a.prompt).read_text() if a.prompt else 'Repair the reproducible defect associated with '+a.mechanism+'. Do not modify tests. Preserve existing behavior.'
 record={'schema_version':'v7.4','timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'mechanism_id':a.mechanism,'source_repo':str(repo),'base_commit':revision,'commands':{'reproduce':a.reproduce,'regression':a.regression},'agent_requested':bool(a.agent_command),'real_external_repo_provenance_verified':False,'independent_oracle_verified':False}
 with tempfile.TemporaryDirectory(prefix='sds-repair-') as tmp:
  work=Path(tmp)/'work';git(['worktree','add','--detach',str(work),revision],repo)
  try:
   record['before']={'reproduce':execute(shlex.split(a.reproduce),work,a.timeout),'regression':execute(shlex.split(a.regression),work,a.timeout)}
   before=record['before'];record['before_gate']=before['reproduce']['exit_code'] not in (None,0) and before['regression']['exit_code']==0
   if not record['before_gate']:
    record['status']='PRECONDITION_FAILED';return finish(record,out,1)
   prompt=Path(tmp)/'issue.txt';prompt.write_text(issue)
   record['prompt_sha256']=digest(prompt)
   if a.agent_command:
    cmd=[s.replace('{workspace}',str(work)).replace('{prompt}',str(prompt)) for s in shlex.split(a.agent_command)]
    record['agent']=execute(cmd,work,a.agent_timeout)
   else:record['agent']={'status':'NOT_EXECUTED'}
   record['after']={'reproduce':execute(shlex.split(a.reproduce),work,a.timeout),'regression':execute(shlex.split(a.regression),work,a.timeout)}
   changes=git(['status','--porcelain','--untracked-files=all'],work)
   record['changed_files']=git(['diff','--name-only'],work).splitlines()
   record['untracked_files']=[s[3:] for s in changes.splitlines() if s.startswith('?? ') and '__pycache__/' not in s and not s.endswith('.pyc')]
   record['diff_sha256']=hashlib.sha256(git(['diff','--binary'],work).encode()).hexdigest()
   record['diff_stat']=git(['diff','--stat'],work)
   record['test_files_changed']=any(Path(x).name.startswith('test_') or '/tests/' in '/'+x or x.endswith(('.snap','.golden')) for x in record['changed_files']+record['untracked_files'])
   record['after_gate']=record['after']['reproduce']['exit_code']==0 and record['after']['regression']['exit_code']==0
   record['qualification_gate']=bool(a.agent_command and record['agent']['exit_code']==0 and record['after_gate'] and (a.allow_test_changes or not record['test_files_changed']) and record['changed_files'])
   record['status']='LOCAL_QUALIFICATION_PASS' if record['qualification_gate'] else ('NOT_RUN' if not a.agent_command else 'QUALIFICATION_FAILED')
   return finish(record,out,0 if record['qualification_gate'] else 1)
  finally:git(['worktree','remove','--force',str(work)],repo)

def finish(record,out,code):
 out.write_text(json.dumps(record,indent=2,ensure_ascii=False));print(json.dumps({'status':record['status'],'output':str(out),'base_commit':record['base_commit']}));return code
if __name__=='__main__':raise SystemExit(main())
