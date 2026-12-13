#!/usr/bin/env python3
import argparse,json,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--task',required=True);p.add_argument('--limit',type=int,default=12);p.add_argument('--json',action='store_true');a=p.parse_args()
routes=json.loads((root/'knowledge/TASK-ROUTING.json').read_text());cards=json.loads((root/'knowledge/mechanisms/mechanism-cards.json').read_text());codes=routes.get(a.task)
if not codes: raise SystemExit('Unknown task. Choose: '+', '.join(routes))
chosen=[x for x in cards if x['source_code'] in codes][:a.limit]
if a.json:print(json.dumps(chosen,indent=2,ensure_ascii=False))
else:
 for c in chosen:print(f"{c['id']} | {c['mechanism']}\n  Trigger: {c['trigger']}\n  Test: {c['verification']}\n")
