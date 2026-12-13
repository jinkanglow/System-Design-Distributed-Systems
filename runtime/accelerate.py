"""Conservative local runtime. Trusted commands only; no security sandbox."""
import argparse, ast, concurrent.futures, hashlib, json, os, pathlib, subprocess, tempfile, time

def digest(b): return hashlib.sha256(b).hexdigest()
def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def atomic(path,data):
    path=pathlib.Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(canonical(data)); name=f.name
    os.replace(name,path)
def snapshot(root):
    root=pathlib.Path(root).resolve(); out={}
    for p in sorted(root.rglob('*')):
        rel=p.relative_to(root)
        if '.git' in rel.parts: continue
        if p.is_symlink(): raise ValueError(f'Unsupported symlink: {rel}')
        if p.is_file(): out[rel.as_posix()]=digest(p.read_bytes())
    return out

def index(root,store):
    root=pathlib.Path(root).resolve(); store=pathlib.Path(store).resolve()
    if store.is_relative_to(root): raise ValueError('Store must be outside repository')
    old=json.loads(store.read_text()) if store.exists() else {}
    if old.get('root')!=str(root) or old.get('schema')!=1: old={}
    before=old.get('files',{}); files=snapshot(root); entries={}; parsed=0
    for name,h in files.items():
        if name in before and before[name]['sha256']==h: entries[name]=before[name]; continue
        entry={'sha256':h,'imports':[],'symbols':[],'status':'opaque'}
        if name.endswith('.py'):
            raw=(root/name).read_bytes()
            if digest(raw)!=h: raise RuntimeError('Repository changed during indexing')
            try:
                tree=ast.parse(raw); parsed+=1; entry['status']='static-python'
                for node in ast.walk(tree):
                    if isinstance(node,ast.Import): entry['imports'] += [a.name for a in node.names]
                    elif isinstance(node,ast.ImportFrom): entry['imports'].append('.'*node.level+(node.module or ''))
                    elif isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)): entry['symbols'].append({'name':node.name,'line':node.lineno})
            except SyntaxError: entry['status']='syntax-error'
        entries[name]=entry
    if snapshot(root)!=files: raise RuntimeError('Repository changed during indexing')
    result={'schema':1,'root':str(root),'files':entries,'parsed':parsed,'reused':sum(name in before and before[name]['sha256']==h for name,h in files.items()),'deleted':sorted(set(before)-set(files)),'limitations':'Static Python imports only; no resolved call graph or runtime paths.'}
    atomic(store,result); return result

def execute(root,argv,timeout=120):
    start=time.monotonic()
    try:
        p=subprocess.run(argv,cwd=root,capture_output=True,text=True,errors='replace',timeout=timeout)
        return {'argv':argv,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'seconds':time.monotonic()-start}
    except subprocess.TimeoutExpired: return {'argv':argv,'exit':None,'status':'timeout','seconds':time.monotonic()-start}

def parallel(root,tasks,workers=4):
    # Only explicitly read-only trusted commands. No concurrent writes supported.
    ids=[t['id'] for t in tasks]
    if len(ids)!=len(set(ids)) or any(t.get('read_only') is not True for t in tasks): raise ValueError('Unique IDs and read-only declaration required')
    done={}; pending={t['id']:t for t in tasks}; before=snapshot(root)
    while pending:
        ready=[t for t in pending.values() if set(t.get('depends',[]))<=done.keys()]
        if not ready: raise ValueError('Cycle or missing dependency')
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            futures={t['id']:pool.submit(execute,root,t['argv'],t.get('timeout',120)) for t in ready if all(done[d].get('exit')==0 for d in t.get('depends',[]))}
            for t in ready:
                i=t['id']; done[i]=futures[i].result() if i in futures else {'status':'blocked','exit':None}; del pending[i]
        if snapshot(root)!=before: raise RuntimeError('Read-only contract violated; discard results')
    return done

def cached(root,store,argv,environment_id,timeout=120):
    root=pathlib.Path(root).resolve(); store=pathlib.Path(store).resolve()
    if store.is_relative_to(root) or not environment_id: raise ValueError('External store and environment fingerprint required')
    before=snapshot(root); key=digest(canonical({'schema':1,'root':str(root),'files':before,'argv':argv,'environment_id':environment_id,'env':digest(canonical(dict(os.environ))),'timeout':timeout})); path=store/(key+'.json')
    if path.exists():
        record=json.loads(path.read_text())
        if record.get('key')==key and record.get('result',{}).get('exit')==0: return {'cache':'hit','historical':True,**record}
    result=execute(root,argv,timeout); record={'key':key,'result':result}
    if snapshot(root)!=before: raise RuntimeError('Repository changed; evidence invalid')
    if result['exit']==0: atomic(path,record)
    return {'cache':'miss','historical':False,**record}

if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='mode',required=True)
    for mode in ('index','parallel','cache'):
        q=s.add_parser(mode); q.add_argument('root'); q.add_argument('input');
        if mode=='cache': q.add_argument('--environment-id',required=True); q.add_argument('--argv',required=True)
    a=p.parse_args(); result=index(a.root,a.input) if a.mode=='index' else parallel(a.root,json.loads(pathlib.Path(a.input).read_text())) if a.mode=='parallel' else cached(a.root,a.input,json.loads(a.argv),a.environment_id)
    print(json.dumps(result,indent=2))
