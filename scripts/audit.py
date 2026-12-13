"""Validate package completeness and nontrivial skill contracts."""
import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def audit():
    errors=[];skills=list((ROOT/'skills').glob('*/SKILL.md'))
    for f in skills:
        t=f.read_text()
        if not t.startswith('---\n') or 'name:' not in t[:300] or 'description:' not in t[:400]:errors.append(f'{f}: missing frontmatter')
        if len(t)<350:errors.append(f'{f}: too short for operational skill')
    for f in ['README.md','AGENTS.md','benchmark/runner.py','benchmark/report.py','benchmark/tasks.json','scripts/install.py','references/THINKING-PROTOCOL.md']:
        if not (ROOT/f).is_file():errors.append(f'missing {f}')
    for task in json.loads((ROOT/'benchmark/tasks.json').read_text())['tasks']:
        for field in ('id','fixture','issue','public_test','hidden_test','kind','source'):
            if not task.get(field):errors.append(f'{task.get("id")}: missing {field}')
        for field in ('public_test','hidden_test'):
            if not (ROOT/'benchmark'/task['fixture']/task[field]).is_file():errors.append(f'{task["id"]}: missing {field}')
    return {'skills':len(skills),'errors':errors,'status':'PASS' if not errors else 'FAIL'}
if __name__=='__main__':
    result=audit();print(json.dumps(result,indent=2));sys.exit(bool(result['errors']))
