#!/usr/bin/env python3
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def validate(root=ROOT):
    errors=[]
    skill_dirs=sorted((root/'skills').iterdir()) if (root/'skills').exists() else []
    if len(skill_dirs)<10: errors.append('Expected >=10 skills')
    for d in skill_dirs:
        if not d.is_dir():continue
        p=d/'SKILL.md'
        if not p.is_file():errors.append(f'Missing {p}');continue
        s=p.read_text(encoding='utf-8')
        if not s.startswith('---\n') or ('\nname: '+d.name+'\n') not in s or '\ndescription:' not in s: errors.append(f'Invalid frontmatter: {d.name}')
    for p in (root/'templates').glob('*.json'):
        try:json.loads(p.read_text(encoding='utf-8'))
        except Exception as e:errors.append(f'{p}: {e}')
    for name in ('README.md','AGENTS.md','references/BOOK-TO-ENGINEERING.md','skills/using-system-design/references/ROUTING.md'):
        if not (root/name).is_file():errors.append(f'Missing {name}')
    return errors
if __name__=='__main__':
    errors=validate()
    print('FAIL: '+'; '.join(errors) if errors else 'PASS: package static validation')
    raise SystemExit(bool(errors))
