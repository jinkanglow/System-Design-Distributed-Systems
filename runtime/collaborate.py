"""Trusted local coordinator; worktrees are not security sandboxes."""
import argparse, concurrent.futures, json, pathlib, re, subprocess, time, sys
import accelerate as a
import semantic as s

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.STDOUT).decode().strip()

def cached_capture(repo,store,languages,environment):
    repo=pathlib.Path(repo).resolve(); store=pathlib.Path(store).resolve()
    if store.is_relative_to(repo) or not environment: raise ValueError('External store and environment identity required')
    # Full native implementation fingerprint; conservative whole-repo invalidation.
    key=a.digest(a.canonical([str(repo),a.snapshot(repo),sorted(set(languages)),environment,a.snapshot(s.CLI.parent.parent),a.digest(a.canonical(dict(__import__('os').environ)))]))
    path=store/key/'semantic.json'
    if path.exists():
        result=json.loads(path.read_text());
        if result['files']==a.snapshot(repo) and result['root']==str(repo): return {'historical':True,'snapshot':result}
    return {'historical':False,'snapshot':s.capture(repo,path.parent,languages)}

def plan(tasks,edges):
    ids={t['id'] for t in tasks}
    if len(ids)!=len(tasks): raise ValueError('Duplicate IDs')
    for t in tasks:
        if not re.fullmatch(r'[A-Za-z0-9_-]+',t['id']) or not t['writes'] or not set(t.get('depends',[]))<=ids: raise ValueError('Invalid task')
        for f in t['writes']:
            p=pathlib.PurePosixPath(f)
            if p.is_absolute() or '..' in p.parts or '.git' in p.parts or '\\' in f or str(p)!=f: raise ValueError('Invalid path')
    deps={t['id']:set(t.get('depends',[])) for t in tasks}; waves=[]; done=set()
    while len(done)<len(ids):
        ready=sorted(i for i in ids-done if deps[i]<=done)
        if not ready: raise ValueError('Dependency cycle')
        waves.append(ready);done.update(ready)
    conflicts=[]
    for i,t in enumerate(tasks):
        for u in tasks[i+1:]:
            x,y=set(t['writes']),set(u['writes']); shared=x&y
            linked=[(p,q) for p,q in edges if (p in x and q in y) or (p in y and q in x)]
            resources=set(t.get('resources',[]))&set(u.get('resources',[]))
            if shared or linked or resources: conflicts.append({'tasks':[t['id'],u['id']],'files':sorted(shared),'edges':linked,'resources':sorted(resources)})
    return {'waves':waves,'conflicts':conflicts,'complete':False}

def run(repo,store,tasks,edges,contracts,regression,workers=4):
    repo=pathlib.Path(repo).resolve();store=pathlib.Path(store).resolve()
    if store.is_relative_to(repo) or store.exists() or not contracts or not regression: raise ValueError('New external store and explicit checks required')
    if git(repo,'status','--porcelain','--untracked-files=all'): raise ValueError('Clean repository required')
    p=plan(tasks,edges)
    if p['conflicts']: raise ValueError('Predicted conflict: '+str(p['conflicts']))
    # Dependent tasks require a new integrated base; do not pretend same-base dispatch supports them.
    if len(p['waves'])!=1: raise ValueError('Dependent tasks require separate integration rounds')
    base=git(repo,'rev-parse','HEAD');store.mkdir(parents=True); report={'base':base,'plan':p,'tasks':{},'status':'blocked','real_agent_qualified':False}; start=time.monotonic()
    def save(): a.atomic(store/'report.json',report)
    def workspace(name):
        path=store/name;git(repo,'worktree','add','--detach',str(path),base);return path
    try:
        paths={t['id']:workspace('task-'+t['id']) for t in tasks}
        def worker(t):
            w=paths[t['id']];before=a.snapshot(w);r=a.execute(w,t['argv'],t.get('timeout',120));after=a.snapshot(w)
            changed=sorted(k for k in before.keys()|after.keys() if before.get(k)!=after.get(k));r['changed']=changed
            if r['exit']!=0 or not changed or not set(changed)<=set(t['writes']) or git(w,'rev-parse','HEAD')!=base: raise RuntimeError('Task failed or exceeded scope: '+t['id'])
            git(w,'add','-A');git(w,'-c','user.name=Runtime','-c','user.email=runtime@example.invalid','commit','-m',t['id']);r['commit']=git(w,'rev-parse','HEAD');return r
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            futures={t['id']:pool.submit(worker,t) for t in tasks}
            for k,f in futures.items(): report['tasks'][k]=f.result();save()
        w=workspace('integration')
        for t in tasks: git(w,'-c','user.name=Runtime','-c','user.email=runtime@example.invalid','cherry-pick',report['tasks'][t['id']]['commit'])
        before=a.snapshot(w);report['checks']=[]
        for cmd in contracts+regression:
            r=a.execute(w,cmd,180);report['checks'].append(r);save()
            if r['exit']!=0 or a.snapshot(w)!=before: raise RuntimeError('Fresh check failed or changed tree')
        if git(repo,'rev-parse','HEAD')!=base or git(repo,'status','--porcelain','--untracked-files=all'): raise RuntimeError('Original repository changed')
        report['candidate_commit']=git(w,'rev-parse','HEAD');report['status']='verified_candidate_not_merged'
    except Exception as e: report['error']=str(e)
    finally: report['seconds']=time.monotonic()-start;save()
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repo');p.add_argument('store');p.add_argument('spec');x=p.parse_args();spec=json.loads(pathlib.Path(x.spec).read_text());r=run(x.repo,x.store,**spec);print(json.dumps(r,indent=2));sys.exit(0 if r['status']=='verified_candidate_not_merged' else 1)
