"""Native Archify evidence adapter. Static evidence, never runtime proof."""
import argparse,json,pathlib,tempfile,sys
import accelerate as a
from native import ROOT
CLI=ROOT/'upstream/archify/archify/bin/archify.mjs'
LANGS=('py','ts','java','go','rust','c','cpp')
def capture(repo,store,languages):
    repo=pathlib.Path(repo).resolve(); store=pathlib.Path(store).resolve()
    if store.is_relative_to(repo): raise ValueError('External store required')
    if not languages or not set(languages)<=set(LANGS): raise ValueError('Unsupported language')
    store.mkdir(parents=True,exist_ok=True); before=a.snapshot(repo); profiles={}
    for lang in dict.fromkeys(languages):
        with tempfile.TemporaryDirectory(dir=store) as tmp:
            p=pathlib.Path(tmp); r=a.execute(repo,['node',str(CLI),'code-analysis','check',str(repo),'--language',lang,'--out',tmp,'--fail-on','never','--json'],180)
            if r['exit']!=0: raise RuntimeError(str(r))
            profiles[lang]={k:json.loads((p/(k+'.json')).read_text()) for k in ('raw-facts','module-graph','findings')}
    if before!=a.snapshot(repo): raise RuntimeError('Source changed during capture')
    result={'root':str(repo),'files':before,'profiles':profiles,'coverage':'static per-language; cross-language and dynamic edges unknown'}
    a.atomic(store/'semantic.json',result); return result

def impact(old,new):
    if set(old['profiles'])!=set(new['profiles']): raise ValueError('Profile mismatch')
    changed={k for k in old['files'].keys()|new['files'].keys() if old['files'].get(k)!=new['files'].get(k)}
    edges=[]
    for snap in (old,new):
        for p in snap['profiles'].values():
            raw=p['raw-facts']; edges.extend((i['from'],i['to']) for i in raw.get('imports',[]) if i.get('resolved') and i.get('to'))
            edges.extend((c['file'],c['target']['file']) for c in raw.get('calls',[]) if c.get('target') and c['target'].get('file'))
    affected=set(changed)
    while True:
        nxt=affected|{src for src,dst in edges if dst in affected}
        if nxt==affected: break
        affected=nxt
    return {'changed':sorted(changed),'affected_candidates':sorted(affected),'complete':False,'reason':'Static reverse reachability over both snapshots; dynamic and cross-language dependencies unknown'}

def select(delta,mapping,risk):
    if risk not in ('low','medium','high'): raise ValueError('Explicit risk required')
    affected=delta['affected_candidates']; missing=[f for f in affected if not mapping.get(f)]
    tests=sorted({t for f in affected for t in mapping.get(f,[])})
    return {'candidate_tests':tests,'unmapped':missing,'full_regression_required':True,'reason':'Candidate prioritization only; static coverage incomplete; high risk always full regression'}

def bind(repo,snap,mechanism,file,line,state,invariant,test):
    repo=pathlib.Path(repo).resolve()
    if str(repo)!=snap['root'] or a.snapshot(repo)!=snap['files']: raise ValueError('Stale capture')
    cards=json.loads((ROOT/'knowledge/mechanisms/mechanism-cards-v7.json').read_text()); card=next((c for c in cards if c['id']==mechanism),None)
    if not card or file not in snap['files'] or not all(isinstance(x,str) and x.strip() for x in (state,invariant,test)): raise ValueError('Explicit mechanism, state, invariant and test required')
    lines=(repo/file).read_text().splitlines()
    if not 1<=line<=len(lines): raise ValueError('Invalid line')
    return {'mechanism':mechanism,'file':file,'line':line,'source':lines[line-1],'sha256':snap['files'][file],'state':state,'invariant':invariant,'test':test,'book_status':card['status'],'status':'candidate binding; not verified'}

def native_query(repo,entry,question,function=None,base=None):
    args=['node',str(CLI),'code-analysis','task','--question',question,'--entry',entry,'--root',str(pathlib.Path(repo).resolve()),'--format','json']
    if function: args+=['--function',function]
    if base: args+=['--base-root',str(pathlib.Path(base).resolve())]
    r=a.execute(repo,args,180)
    if r['exit']!=0: raise RuntimeError(str(r))
    return json.loads(r['stdout'])

def drift(repo,base,head,ir,out):
    import re
    if not all(re.fullmatch('[0-9a-f]{40}',x) for x in (base,head)): raise ValueError('Full Git SHA required')
    out=pathlib.Path(out).resolve(); repo=pathlib.Path(repo).resolve()
    if out.exists() or out.is_relative_to(repo): raise ValueError('New external output required')
    r=a.execute(repo,['node',str(CLI),'code-analysis','drift',str(repo),'--base',base,'--head',head,'--ir',str(pathlib.Path(ir).resolve()),'--out',str(out),'--json'],180)
    if r['exit']!=0: raise RuntimeError(str(r))
    return json.loads(r['stdout'])

if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('capture');q.add_argument('repo');q.add_argument('store');q.add_argument('--languages',nargs='+',required=True)
    q=s.add_parser('impact');q.add_argument('old');q.add_argument('new');q.add_argument('--mapping');q.add_argument('--risk',choices=['low','medium','high'],default='high')
    q=s.add_parser('query');q.add_argument('repo');q.add_argument('entry');q.add_argument('question');q.add_argument('--function');q.add_argument('--base')
    q=s.add_parser('drift');[q.add_argument(x) for x in ('repo','base','head','ir','out')]
    q=s.add_parser('bind');[q.add_argument(x) for x in ('repo','snapshot','mechanism','file')];q.add_argument('line',type=int);[q.add_argument(x) for x in ('state','invariant','test')]
    x=p.parse_args(); load=lambda f:json.loads(pathlib.Path(f).read_text())
    if x.cmd=='capture': r=capture(x.repo,x.store,x.languages)
    elif x.cmd=='impact':
        r=impact(load(x.old),load(x.new));r['test_selection']=select(r,load(x.mapping) if x.mapping else {},x.risk)
    elif x.cmd=='query': r=native_query(x.repo,x.entry,x.question,x.function,x.base)
    elif x.cmd=='drift': r=drift(x.repo,x.base,x.head,x.ir,x.out)
    else: r=bind(x.repo,load(x.snapshot),x.mechanism,x.file,x.line,x.state,x.invariant,x.test)
    print(json.dumps(r,indent=2))
