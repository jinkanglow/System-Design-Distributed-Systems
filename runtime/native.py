"""Native source integration; trusted local repositories and commands only."""
import argparse, hashlib, json, pathlib, shutil, subprocess, sys, os
import accelerate as a
ROOT=pathlib.Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'integration/native-manifest.json'
def manifest(): return json.loads(MANIFEST.read_text())
def audit():
    result={}
    for name,rec in manifest().items():
        p=ROOT/'upstream'/name
        actual={f.relative_to(p).as_posix():a.digest(f.read_bytes()) for f in p.rglob('*') if f.is_file()}
        result[name]={'verified':actual==rec['files'],'files':len(actual),'archive_commit':rec['archive_commit'],'skills':len(rec['skills'])}
    return result

def install(dest):
    dest=pathlib.Path(dest).resolve()
    if dest.exists(): raise ValueError('Destination must not exist')
    if not all(r['verified'] for r in audit().values()): raise ValueError('Native source integrity failure')
    dest.mkdir(parents=True)
    sp=dest/'superpowers'; shutil.copytree(ROOT/'upstream/superpowers',sp)
    # Keep upstream originals byte-identical. Only installed overlay is modified.
    stages={'using-superpowers':'Before repository exploration, run the discover stage after selecting the applicable native process skill.','brainstorming':'Use discover before proposing architecture; inspect design and thinking skills when relevant.','systematic-debugging':'Use discover to locate evidence before forming hypotheses; use the native scientific-method skill for competing explanations when useful.','writing-plans':'Use discover to refresh the index and plan independent read-only analyses. Use parallel stage only for trusted read-only commands.','dispatching-parallel-agents':'Use parallel stage for independent read-only commands; native agent dispatch remains responsible for isolated writes.','executing-plans':'Refresh discover after edits when architecture evidence is needed. Historical cache is not fresh verification.','verification-before-completion':'Run verify with the actual test command; never use cached success for completion.','requesting-code-review':'Refresh discover and inspect native Archify findings; do not treat static edges as runtime traces.'}
    for skill,rule in stages.items():
        p=sp/'skills'/skill/'SKILL.md'
        with p.open('a',encoding='utf8') as f: f.write('\n\n## Unified Engineering Runtime integration (local overlay)\n'+rule+'\nRuntime root: `'+str(ROOT)+'`. Read `integration/LIFECYCLE.md` there for exact commands. Preserve all native workflow gates.\n')
    for name in ('cc-thinking-skills','system-design-skills'): shutil.copytree(ROOT/'upstream'/name,dest/name)
    # Archify skill is discoverable by path, with native CLI and references retained.
    return {'superpowers':str(sp),'thinking':str(dest/'cc-thinking-skills'),'design':str(dest/'system-design-skills'),'archify_skill':str(ROOT/'upstream/archify/archify/SKILL.md'),'local_plugin':str(ROOT)}

def stage(mode,repo,store,language='py',tasks=None,argv=None):
    repo=pathlib.Path(repo).resolve(); store=pathlib.Path(store).resolve()
    if store.is_relative_to(repo): raise ValueError('External evidence directory required')
    store.mkdir(parents=True,exist_ok=True)
    if mode=='discover':
        idx=a.index(repo,store/'index.json')
        cli=ROOT/'upstream/archify/archify/bin/archify.mjs'
        cmd=['node',str(cli),'code-analysis','check',str(repo),'--language',language,'--fail-on','never','--json']
        # Native analysis cache bound to installed native code and Node identity.
        node=subprocess.check_output(['node','--version'],text=True).strip()
        native_hash=a.digest(a.canonical(a.snapshot(ROOT/'upstream/archify')))
        evidence=a.cached(repo,store/'cache',cmd,node+':'+native_hash,timeout=180)
        result=evidence['result']; report=json.loads(result['stdout']) if result['exit']==0 else None
        return {'index':{k:idx[k] for k in ('parsed','reused','deleted')},'archify':evidence,'report':report,'qualified':False,'note':'Static analysis; historical cache is not fresh verification.'}
    if mode=='parallel': return a.parallel(repo,tasks)
    if mode=='verify':
        if not argv: raise ValueError('Explicit test argv required')
        before=a.snapshot(repo); result=a.execute(repo,argv,180); after=a.snapshot(repo)
        record={'historical':False,'before':a.digest(a.canonical(before)),'after':a.digest(a.canonical(after)),'result':result,'passed':result['exit']==0 and before==after}
        a.atomic(store/'fresh-verification.json',record); return record
    raise ValueError(mode)
if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True); s.add_parser('audit'); q=s.add_parser('install');q.add_argument('dest'); q=s.add_parser('stage');q.add_argument('mode',choices=['discover','parallel','verify']);q.add_argument('repo');q.add_argument('store');q.add_argument('--language',default='py');q.add_argument('--tasks');q.add_argument('--argv'); x=p.parse_args()
    r=audit() if x.cmd=='audit' else install(x.dest) if x.cmd=='install' else stage(x.mode,x.repo,x.store,x.language,json.loads(pathlib.Path(x.tasks).read_text()) if x.tasks else None,json.loads(x.argv) if x.argv else None)
    print(json.dumps(r,indent=2)); sys.exit(1 if (x.cmd=='audit' and not all(v['verified'] for v in r.values())) or (x.cmd=='stage' and x.mode=='verify' and not r['passed']) else 0)
