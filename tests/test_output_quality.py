import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class OutputQuality(unittest.TestCase):
 def test_all_existing_skills_have_distinct_gates(self):
  gates=[p.read_text().split("## Output quality gate (v8.6)\n")[1].splitlines()[0] for p in (ROOT/"skills").glob("*/SKILL.md")]
  self.assertEqual(len(gates),22)
  self.assertEqual(len(set(gates)),22)
 def test_native_references_exist(self):
  for path in ["upstream/cc-thinking-skills/skills/thinking-scientific-method/SKILL.md","upstream/superpowers/skills/test-driven-development/SKILL.md","upstream/system-design-skills/skills/consistency-coordination/SKILL.md","references/OUTPUT-QUALITY.md"]:
   self.assertTrue((ROOT/path).is_file(),path)
