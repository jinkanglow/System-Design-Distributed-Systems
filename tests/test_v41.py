import sys,unittest,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from audit import audit
from install import install
class TestV41(unittest.TestCase):
 def test_audit(self):
  result=audit();self.assertEqual(result['errors'],[]);self.assertGreaterEqual(result['skills'],22)
 def test_install_non_destructive(self):
  with tempfile.TemporaryDirectory() as d:
   installed,skipped=install(d);self.assertGreaterEqual(len(installed),22);self.assertFalse(skipped)
   path=Path(d)/'.claude/skills/using-system-design/SKILL.md';path.write_text('custom user skill')
   installed,skipped=install(d);self.assertIn('using-system-design',skipped);self.assertEqual(path.read_text(),'custom user skill')
if __name__=='__main__':unittest.main()
