import json,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
a=json.loads((root/'knowledge/qualification/passage-evidence-v73.json').read_text())
located=sum(x['status']=='term-located-not-claim-verified' for x in a)
print(json.dumps({'total':len(a),'term_located':located,'claim_verified':0,'unverified':len(a)-located},indent=2))
if '--require-all' in sys.argv and located!=len(a):sys.exit(1)
if '--require-claim-verification' in sys.argv:sys.exit(1)
