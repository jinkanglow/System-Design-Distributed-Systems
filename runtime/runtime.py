import argparse,json,pathlib,subprocess,re,hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
REPOS=json.loads((ROOT/'runtime/upstreams.json').read_text())
def git(*args):
 return subprocess.check_output(['git',*map(str,args)],text=True,timeout=120).strip()
def fetch(name,commit):
 if name not in REPOS or not re.fullmatch('[0-9a-f]{40}',commit): raise ValueError('Require known upstream and full commit SHA')
 dest=ROOT/'upstream'/name
 if dest.exists(): raise ValueError('Destination already exists; inspect before replacing')
 dest.parent.mkdir(exist_ok=True)
 git('clone','--no-checkout','https://github.com/'+REPOS[name]+'.git',dest)
 git('-C',dest,'checkout','--detach',commit)
 if git('-C',dest,'rev-parse','HEAD')!=commit: raise RuntimeError('Commit mismatch')
def inventory():
 out={}
 for name in REPOS:
  p=ROOT/'upstream'/name
  if not (p/'.git').exists():
   m=ROOT/'integration/native-manifest.json'
   if p.is_dir() and m.exists():
    r=json.loads(m.read_text())[name];out[name]={'status':'archive-present-not-qualified','commit':r['archive_commit'],'skills':r['skills'],'licenses':r['licenses']};continue
   out[name]={'status':'missing'};continue
  files=git('-C',p,'ls-files').splitlines()
  out[name]={'status':'present-not-qualified','commit':git('-C',p,'rev-parse','HEAD'),'dirty':bool(git('-C',p,'status','--porcelain')),'skills':[f for f in files if f.endswith('SKILL.md')],'licenses':[f for f in files if pathlib.Path(f).name.lower().startswith(('license','copying','notice'))]}
 return out
def plan(task,risk):
 words=set(re.findall(r'[a-z0-9]+',task.lower()))
 high=bool(words & {'transaction','payment','security','migration','concurrency','distributed','authentication','authorization','durability','performance'})
 mode='deep' if high or risk=='high' else 'standard' if risk=='medium' else 'fast'
 engines=['superpowers'] if mode=='fast' else ['superpowers','archify','cc-thinking-skills']
 if mode=='deep': engines+=['system-design-skills','system-design-primer']
 cards=json.loads((ROOT/'knowledge/mechanisms/mechanism-cards-v7.json').read_text())
 def score(c): return len(words & set(re.findall(r'[a-z0-9]+',(' '.join(str(c.get(k,'')) for k in ['mechanism','trigger','engineering_category'])).lower())))
 selected=[{'id':c['id'],'mechanism':c['mechanism'],'status':'source-review-required'} for c in sorted(cards,key=score,reverse=True) if score(c)>0][:6 if mode=='deep' else 3]
 inv=inventory()
 return {'mode':mode,'upstreams':{n:inv[n] for n in engines},'mechanisms':selected,'execution':'agent must inspect native skill and project evidence; no automatic execution','gates':['reproduce defect when applicable','minimal change','targeted tests','risk-based regression','record evidence']}
if __name__=='__main__':
 p=argparse.ArgumentParser();s=p.add_subparsers(dest='cmd',required=True);s.add_parser('inventory');f=s.add_parser('fetch');f.add_argument('name',choices=REPOS);f.add_argument('commit');q=s.add_parser('plan');q.add_argument('task');q.add_argument('--risk',choices=['low','medium','high'],default='medium');a=p.parse_args()
 if a.cmd=='fetch': fetch(a.name,a.commit)
 else: print(json.dumps(inventory() if a.cmd=='inventory' else plan(a.task,a.risk),indent=2))
