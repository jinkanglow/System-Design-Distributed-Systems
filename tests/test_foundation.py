import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class Foundation(unittest.TestCase):
 def test_sources(self):
  d=json.loads((ROOT/'knowledge/SOURCE-REGISTRY.json').read_text());self.assertEqual(len(d),5)
 def test_books(self):
  d=json.loads((ROOT/'knowledge/BOOK-MECHANISMS.json').read_text());self.assertEqual(len(d),6)
 def test_contracts(self):
  self.assertTrue((ROOT/'integration/UPSTREAM-ADAPTERS.md').exists())
