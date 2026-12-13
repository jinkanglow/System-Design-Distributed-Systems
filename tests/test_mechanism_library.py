import unittest,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[1]
class MechanismLibraryTests(unittest.TestCase):
 def test_card_schema(self):
  cards=json.loads((R/'knowledge/mechanisms/mechanism-cards.json').read_text());self.assertGreaterEqual(len(cards),65);self.assertEqual(len({c['id'] for c in cards}),len(cards));
  for c in cards:
   for k in ('book','chapter_hint','mechanism','trigger','causal_chain','verification','counterexample_or_failure_mode','required_evidence'):self.assertTrue(c[k],(c['id'],k))
 def test_routing(self):
  cards=json.loads((R/'knowledge/mechanisms/mechanism-cards.json').read_text());routes=json.loads((R/'knowledge/TASK-ROUTING.json').read_text());codes={c['source_code'] for c in cards};self.assertTrue(all(set(v)<=codes for v in routes.values()))
 def test_query(self):
  p=subprocess.run([sys.executable,str(R/'scripts/query_mechanisms.py'),'--task','performance','--limit','3','--json'],capture_output=True,text=True);self.assertEqual(p.returncode,0,p.stderr);self.assertEqual(len(json.loads(p.stdout)),3)
if __name__=='__main__':unittest.main()
