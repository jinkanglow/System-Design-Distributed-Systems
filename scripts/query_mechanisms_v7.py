#!/usr/bin/env python3
import argparse,json,pathlib
p=argparse.ArgumentParser();p.add_argument('--task',required=True);p.add_argument('--limit',type=int,default=8);p.add_argument('--id');a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[1]
items=json.loads((root/'knowledge/mechanisms/mechanism-cards-v7.json').read_text())
q=a.task.lower(); found=[x for x in items if (not a.id or x['id']==a.id) and (q in (x['mechanism']+' '+x['trigger']+' '+x['engineering_category']+' '+x['causal_chain']).lower() or q=='all')]
print(json.dumps(found[:a.limit],ensure_ascii=False,indent=2))
