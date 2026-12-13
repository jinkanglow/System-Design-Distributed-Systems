#!/usr/bin/env python3
import json,pathlib,sys
r=pathlib.Path(__file__).resolve().parents[1];cards=json.loads((r/'knowledge/mechanisms/mechanism-cards-v7.json').read_text()); ids={x['id'] for x in cards};fields=['preconditions','state_transitions','invariants','failure_paths','technical_decisions','implementation_patterns','test_cases','acceptance_criteria'];issues=[]
for c in cards:
 for f in fields:
  if not isinstance(c.get('eight_layers',{}).get(f),list) or not c['eight_layers'][f]:issues.append(f'{c["id"]} missing {f}')
 for d in c.get('dependencies',[]):
  if d['id'] not in ids or d['id']==c['id']:issues.append(f'{c["id"]} invalid dependency {d["id"]}')
 if c['execution_status']!='NOT_RUN':issues.append(f'{c["id"]} unjustified status')
print(f'cards={len(cards)} dependency_edges={sum(len(c["dependencies"]) for c in cards)} issues={len(issues)}');print('\n'.join(issues));sys.exit(bool(issues))
