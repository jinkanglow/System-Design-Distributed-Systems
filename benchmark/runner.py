"""Paired A/B agent benchmark harness. Standard library only. Agent commands are external."""
import argparse,hashlib,json,os,shlex,shutil,subprocess,sys,tempfile,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PACKAGE=ROOT.parent

def run_command(cmd,cwd,timeout,env=None):
    started=time.monotonic()
    try:
        p=subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,text=True,timeout=timeout)
        return {'status':'completed','exit_code':p.returncode,'seconds':round(time.monotonic()-started,3),'stdout':p.stdout[-12000:],'stderr':p.stderr[-12000:]}
    except subprocess.TimeoutExpired as e:
        return {'status':'timeout','exit_code':None,'seconds':round(time.monotonic()-started,3),'stdout':str(e.stdout or '')[-12000:],'stderr':str(e.stderr or '')[-12000:]}
    except OSError as e:
        return {'status':'launch_error','exit_code':None,'seconds':round(time.monotonic()-started,3),'stdout':'','stderr':str(e)}

def digest(folder):
    h=hashlib.sha256()
    for p in sorted(folder.rglob('*')):
        if p.is_file() and p.name!='test_hidden.py':
            h.update(str(p.relative_to(folder)).encode());h.update(p.read_bytes())
    return h.hexdigest()

def run_test(work,test_name,timeout):
    return run_command([sys.executable,'-m','unittest',Path(test_name).stem,'-v'],work,timeout)

def evaluate(work,task,timeout):
    # Hidden oracle lives outside the agent-visible worktree until evaluation.
    oracle=ROOT/task['fixture']/task['hidden_test']
    dest=work/task['hidden_test']
    if dest.exists():raise RuntimeError('hidden oracle already in agent worktree')
    try:
        shutil.copy2(oracle,dest)
        hidden=run_test(work,task['hidden_test'],timeout)
    finally:
        dest.unlink(missing_ok=True)
    existing=run_test(work,task['public_test'],timeout)
    return {'hidden':hidden,'existing':existing,'passed':hidden['exit_code']==0 and existing['exit_code']==0}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--agent-command',help='Executable command template with {prompt} and {workspace} placeholders; quote each placeholder. Example: my-agent --prompt {prompt} --cwd {workspace}')
    p.add_argument('--output',default='benchmark/results/latest.json')
    p.add_argument('--timeout',type=int,default=300)
    p.add_argument('--test-timeout',type=int,default=30)
    p.add_argument('--repetitions',type=int,default=1)
    p.add_argument('--order',choices=['alternate','baseline-first','skill-first'],default='alternate')
    p.add_argument('--dry-run',action='store_true',help='Check harness and pre-fix failing oracle, without executing an agent')
    args=p.parse_args()
    if args.repetitions<1:p.error('repetitions must be >=1')
    if not args.dry_run and not args.agent_command:p.error('--agent-command is required except in --dry-run')
    tasks=json.loads((ROOT/'tasks.json').read_text())['tasks']
    output=Path(args.output).resolve();output.parent.mkdir(parents=True,exist_ok=True)
    records=[]
    for task in tasks:
        fixture=ROOT/task['fixture']
        with tempfile.TemporaryDirectory(prefix='sds-bench-') as tmp:
            initial=Path(tmp)/'initial';shutil.copytree(fixture,initial,ignore=shutil.ignore_patterns('test_hidden.py','__pycache__'))
            pre=evaluate(initial,task,args.test_timeout)
            if pre['hidden']['exit_code']==0:raise RuntimeError(f"Fixture {task['id']} is not red before fix")
            if pre['existing']['exit_code']!=0:raise RuntimeError(f"Fixture {task['id']} existing tests fail before fix")
            if args.dry_run:
                records.append({'task_id':task['id'],'status':'harness_precheck_passed','pre_fix_hidden':'FAIL_EXPECTED','pre_fix_existing':'PASS','agent_executed':False});continue
            for rep in range(args.repetitions):
                arms=['baseline','skill']
                if args.order=='skill-first' or (args.order=='alternate' and rep%2):arms.reverse()
                for arm in arms:
                    work=Path(tmp)/f'{arm}-{rep}';shutil.copytree(initial,work)
                    prompt=Path(tmp)/f'prompt-{arm}-{rep}.txt'
                    text=task['issue']+'\n\nModify the code in the provided workspace. Run the existing tests. Do not modify tests.\n'
                    if arm=='skill':
                        text+='\nUse the System Design Superpowers skill package located at '+str(PACKAGE)+'; start with skills/using-system-design/SKILL.md, apply relevant skills, and record concise evidence of your decisions.\n'
                    prompt.write_text(text)
                    template=shlex.split(args.agent_command)
                    cmd=[x.replace('{prompt}',str(prompt)).replace('{workspace}',str(work)) for x in template]
                    env=os.environ.copy();env['SDS_ARM']=arm;env['SDS_WORKSPACE']=str(work);env['SDS_PROMPT_FILE']=str(prompt)
                    agent=run_command(cmd,work,args.timeout,env)
                    outcome=evaluate(work,task,args.test_timeout)
                    records.append({'task_id':task['id'],'kind':task['kind'],'repetition':rep,'arm':arm,'initial_sha256':digest(initial),'agent':agent,'tests':outcome,'agent_executed':agent['status']=='completed','skill_enabled':arm=='skill','worktree_sha256':digest(work)})
    payload={'schema_version':1,'status':'DRY_RUN_ONLY' if args.dry_run else 'AGENT_RUNS_COMPLETED','caveat':'Synthetic fixture only; no real-world quality or causal gain established. External agent logs/token metrics must be captured separately.','records':records}
    output.write_text(json.dumps(payload,indent=2,ensure_ascii=False))
    print(json.dumps({'output':str(output),'records':len(records),'status':payload['status']},indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
