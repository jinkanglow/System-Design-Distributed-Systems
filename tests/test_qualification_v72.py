import json, pathlib, subprocess,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class QualificationV72(unittest.TestCase):
 def test_72_records_and_60_distinct_drafts(self):
  rows=json.loads((ROOT/'knowledge/qualification/qualification-records.json').read_text());self.assertEqual(len(rows),72)
  drafts=[r for r in rows if 'mechanism-specific-draft' in r['qualification_level']];self.assertEqual(len(drafts),60)
  self.assertEqual(len({r['technical_decision'] for r in drafts}),60)
  self.assertEqual(len({r['deterministic_test_plan'] for r in drafts}),60)
 def test_structural_gate(self):
  p=subprocess.run([sys.executable,str(ROOT/'scripts/qualify_mechanisms_v72.py'),'--require','structural'],capture_output=True);self.assertEqual(p.returncode,0,p.stdout.decode()+p.stderr.decode())
 def test_source_gate_rejects_unverified(self):
  p=subprocess.run([sys.executable,str(ROOT/'scripts/qualify_mechanisms_v72.py'),'--require','source'],capture_output=True);self.assertNotEqual(p.returncode,0)
 def test_agent_brief(self):
  p=subprocess.run([sys.executable,str(ROOT/'scripts/agent_mechanism_brief.py'),'PERF-016','--repository','/tmp/sample'],capture_output=True);self.assertEqual(p.returncode,0,p.stderr.decode());self.assertIn('eBPF',p.stdout.decode())
if __name__=='__main__':unittest.main()
