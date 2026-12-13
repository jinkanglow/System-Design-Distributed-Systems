#!/usr/bin/env python3
"""Fail closed on incomplete qualifications; machine-readable status."""
import argparse,json,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('--require',choices=['all-specs','all-source-verified','schema'],default='schema');p.add_argument('--json',action='store_true');a=p.parse_args()
 cards=json.loads((ROOT/'knowledge/qualification/qualification-records.json').read_text());loc=json.loads((ROOT/'knowledge/qualification/source-locators.json').read_text());edges=json.loads((ROOT/'knowledge/qualification/reviewed-dependency-edges.json').read_text())
 ids={c['id'] for c in cards};fields=['preconditions','state_transitions','invariants','failure_paths','technical_decision','implementation_pattern','deterministic_test_plan','acceptance_criteria','applicability_boundary']
 errors=[]
 if len(ids)!=72 or len(cards)!=72 or len(loc)!=72:errors.append('72 unique records and source locators required')
 for c in cards:
  if c['qualification_level']!='not-yet-qualified' and any(not c.get(f) for f in fields):errors.append(c['id']+' missing required qualified fields')
 for e in edges:
  if e['from'] not in ids or e['to'] not in ids:errors.append('dangling reviewed edge')
 specs=sum(c['qualification_level'].startswith('engineering-specification-reviewed') for c in cards);source=sum(c['qualification_level']=='source-passage-verified' for c in cards)
 if a.require=='all-specs' and specs!=72:errors.append(f'only {specs}/72 specifications qualified')
 if a.require=='all-source-verified' and source!=72:errors.append(f'only {source}/72 passage-verified')
 result={'total':len(cards),'engineering_specs':specs,'pending':len(cards)-specs,'source_passage_verified':source,'reviewed_edges':len(edges),'errors':errors,'passed':not errors}
 print(json.dumps(result,indent=2) if a.json else str(result));return 1 if errors else 0
if __name__=='__main__':sys.exit(main())
