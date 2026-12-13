#!/usr/bin/env python3
import argparse,json,pathlib,sys
root=pathlib.Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('mechanism_id');a.add_argument('--repository',required=True);a.add_argument('--json',action='store_true');args=a.parse_args()
rows=json.loads((root/'knowledge/qualification/qualification-records.json').read_text());r=next((x for x in rows if x['id']==args.mechanism_id),None)
if not r:sys.exit('Unknown mechanism ID')
brief={'repository':args.repository,'mechanism':r['id'],'source_status':r['source_anchor_status'],'task':'Inspect repository; establish failing reproduction; validate preconditions; apply smallest justified change; execute regression and report evidence','preconditions':r['preconditions'],'invariants':r['invariants'],'failure_paths':r['failure_paths'],'decision':r['technical_decision'],'implementation':r['implementation_pattern'],'test':r['deterministic_test_plan'],'acceptance':r['acceptance_criteria'],'boundaries':r['applicability_boundary'],'evidence_required':r['evidence_required'],'warning':'This is a draft specification, not a verified repair.'}
print(json.dumps(brief,ensure_ascii=False,indent=2))
