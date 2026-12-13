import argparse,json,statistics
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('result');a=p.parse_args()
data=json.loads(Path(a.result).read_text())
print('# Agent Engineering Benchmark Report')
print('Status:',data['status'])
for arm in ('baseline','skill'):
    r=[x for x in data['records'] if x.get('arm')==arm]
    if not r:continue
    ok=sum(x['tests']['passed'] for x in r)
    print(f'{arm}: {ok}/{len(r)} fully passed; agent launch failures: {sum(x["agent"]["status"]!="completed" for x in r)}')
print('NOTE: No causal inference from single trials. Architecture, security, performance, and reasoning quality require separately specified reviewers and instrumentation.')
