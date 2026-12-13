#!/usr/bin/env python3
import argparse,json,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
P=ROOT/'knowledge/qualification/qualification-records.json'
REQUIRED=('preconditions','state_transitions','invariants','failure_paths','technical_decision','implementation_pattern','deterministic_test_plan','acceptance_criteria','applicability_boundary','evidence_required')
def audit():
 rows=json.loads(P.read_text()); ids=[r['id'] for r in rows]; errors=[]
 if len(ids)!=72 or len(set(ids))!=72:errors.append('expected 72 unique IDs')
 for r in rows:
  for k in REQUIRED:
   if not r.get(k):errors.append(f"{r['id']}: missing {k}")
 return rows,errors
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--require',choices=['structural','source','executed'],default='structural');a.add_argument('--json',action='store_true');args=a.parse_args()
 rows,errors=audit(); drafted=sum('mechanism-specific-draft' in r['qualification_level'] for r in rows)
 reviewed=sum('engineering-specification-reviewed' in r['qualification_level'] for r in rows)
 source_verified=sum(r.get('source_anchor_status')=='passage-verified' for r in rows)
 executed=sum(r.get('execution_evidence',{}).get('verified') is True for r in rows)
 if args.require=='source' and source_verified!=72:errors.append(f'source verified {source_verified}/72')
 if args.require=='executed' and executed!=72:errors.append(f'executed {executed}/72')
 report={'total':len(rows),'drafted':drafted,'previously_reviewed':reviewed,'source_passage_verified':source_verified,'repository_executed':executed,'errors':errors}
 if args.json:print(json.dumps(report,indent=2))
 else:print(report)
 sys.exit(bool(errors))
