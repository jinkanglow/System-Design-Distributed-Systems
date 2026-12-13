"""Conservative multi-wave orchestration over the existing coordinator.
Trusted commands only. No automatic merge or security sandbox.
"""
import argparse, json, pathlib, os, sys, shutil, time
import accelerate as a
import collaborate as c

def budget(risk, limit, ready):
    if risk not in ('low','medium','high') or type(limit)!=int or limit<1: raise ValueError('Invalid budget')
    return min(limit,ready,1 if risk=='high' else 2 if risk=='medium' else 4)

def host_probe():
    return {name:shutil.which(name) for name in ('codex','claude','docker')}

def run(repo,store,tasks,edges,contracts,regression,environment,risk='high',workers=4):
    repo=pathlib.Path(repo).resolve(); store=pathlib.Path(store).resolve()
    if store.exists() or store.is_relative_to(repo) or repo.is_relative_to(store) or not environment or not tasks or not contracts or not regression: raise ValueError('New external store, tasks, checks and environment required')
    if c.git(repo,'status','--porcelain','--untracked-files=all'): raise ValueError('Clean repository required')
    p=c.plan(tasks,edges); base=c.git(repo,'rev-parse','HEAD'); store.mkdir(parents=True)
    report={'base':base,'environment':environment,'environment_hash':a.digest(a.canonical(dict(os.environ))),'waves':[],'status':'blocked','real_agent_qualified':False,'hosts':host_probe()}; start=time.monotonic(); anchor=store/'anchor'; current=base
    def save(): a.atomic(store/'report.json',report)
    save()
    try:
        c.git(repo,'worktree','add','--detach',str(anchor),base)
        byid={t['id']:t for t in tasks}
        for wave in p['waves']:
            pending=list(wave)
            while pending:
                batch=[]; cap=budget(risk,workers,len(pending))
                for ident in pending:
                    candidate={**byid[ident],'depends':[]}
                    if len(batch)<cap and not c.plan(batch+[candidate],edges)['conflicts']: batch.append(candidate)
                folder=store/('wave-%04d'%len(report['waves']))
                record={'base':current,'tasks':[t['id'] for t in batch],'state':str(folder),'status':'running'};report['waves'].append(record);save()
                result=c.run(anchor,folder,batch,edges,contracts,regression,workers=len(batch));record['result']=result;record['status']=result['status'];save()
                if result['status']!='verified_candidate_not_merged': raise RuntimeError('Wave blocked')
                current=result['candidate_commit'];c.git(anchor,'checkout','--detach',current)
                pending=[i for i in pending if i not in record['tasks']]
        if c.git(repo,'rev-parse','HEAD')!=base or c.git(repo,'status','--porcelain','--untracked-files=all'): raise RuntimeError('Original repository changed')
        report['candidate_commit']=current;report['status']='verified_candidate_not_merged'
    except Exception as e: report['error']=str(e)
    finally: report['seconds']=time.monotonic()-start;save()
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repo');p.add_argument('store');p.add_argument('spec');x=p.parse_args();r=run(x.repo,x.store,**json.loads(pathlib.Path(x.spec).read_text()));print(json.dumps(r,indent=2));sys.exit(0 if r['status']=='verified_candidate_not_merged' else 1)
