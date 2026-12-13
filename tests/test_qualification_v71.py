import json,pathlib,subprocess,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class QualificationTests(unittest.TestCase):
 def test_schema_gate(self):
  p=subprocess.run([sys.executable,str(ROOT/'scripts/qualify_mechanisms.py'),'--require','schema'],capture_output=True);self.assertEqual(p.returncode,0,p.stdout.decode())
 def test_all_specs_gate_fails_closed(self):
  p=subprocess.run([sys.executable,str(ROOT/'scripts/qualify_mechanisms.py'),'--require','all-specs'],capture_output=True);self.assertNotEqual(p.returncode,0)
 def test_no_unverified_page_numbers(self):
  a=json.loads((ROOT/'knowledge/qualification/source-locators.json').read_text());self.assertTrue(all(x['page_number'] is None for x in a))
