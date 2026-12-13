import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class EvidenceTests(unittest.TestCase):
 def test_all_72_have_audit_records(self):
  a=json.loads((ROOT/'knowledge/qualification/passage-evidence-v73.json').read_text());self.assertEqual(len(a),72)
 def test_no_lexical_match_claims_qualification(self):
  a=json.loads((ROOT/'knowledge/qualification/qualification-records.json').read_text());self.assertTrue(all(not x['qualified'] for x in a))
 def test_source_sha256_present(self):
  a=json.loads((ROOT/'knowledge/qualification/passage-evidence-v73.json').read_text());self.assertTrue(all(len(x['source_sha256'])==64 for x in a))
