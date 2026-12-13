"""Prepare real SWE-bench tasks and grade externally produced agent patches.
Run evaluator on a separate trusted host; never expose dataset to agent.
"""
import argparse,json,re,subprocess,sys,hashlib
from pathlib import Path

def public_task(row):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",row['repo']): raise ValueError('invalid repository')
    if not re.fullmatch(r'[0-9a-f]{40}',row['base_commit']): raise ValueError('invalid commit')
    return {k:row[k] for k in ('instance_id','repo','base_commit','problem_statement')}

def predictions(row,patch,model):
    return {'instance_id':row['instance_id'],'model_name_or_path':model,'model_patch':patch}

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','gold','baseline','agent','evaluate']);p.add_argument('--row',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--patch',type=Path);p.add_argument('--model',default='agent');p.add_argument('--predictions',type=Path);p.add_argument('--run-id',default='qualification');a=p.parse_args()
    row=json.loads(a.row.read_text());task=public_task(row)
    if a.mode=='prepare': result=task
    elif a.mode=='evaluate':
        if not a.predictions:p.error('--predictions required')
        cmd=[sys.executable,'-m','swebench.harness.run_evaluation','--dataset_name','SWE-bench/SWE-bench_Verified','--instance_ids',task['instance_id'],'--predictions_path',str(a.predictions.resolve()),'--max_workers','1','--run_id',a.run_id]
        r=subprocess.run(cmd,capture_output=True,text=True);result={'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr,'status':'EVALUATOR_EXECUTED' if r.returncode==0 else 'EVALUATOR_FAILED','qualification':'NOT_ADJUDICATED'}
    else:
        if a.mode=='agent' and not a.patch:p.error('--patch required')
        patch=row['patch'] if a.mode=='gold' else '' if a.mode=='baseline' else a.patch.read_text()
        result=predictions(row,patch,a.mode if a.mode!='agent' else a.model)
        a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result)+'\n');return 0
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+'\n');return result.get('exit_code',0)
if __name__=='__main__':raise SystemExit(main())
