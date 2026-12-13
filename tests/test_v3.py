import unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
class V3Tests(unittest.TestCase):
 def test_skill_frontmatter(self):
  for p in (R/'skills').glob('*/SKILL.md'):
   s=p.read_text();self.assertTrue(s.startswith('---\n'),str(p));self.assertIn('name:',s)
 def test_performance_gate(self):
  s=(R/'skills/performance-engineering/SKILL.md').read_text()
  for x in ['Utilization','Saturation','Errors','NOT_MEASURED','hypothesis']:
   self.assertIn(x,s)
 def test_thinking_gate(self):
  s=(R/'skills/critical-thinking/SKILL.md').read_text()
  for x in ['counterexample','hypothesis','test']:
   self.assertIn(x,s)
if __name__=='__main__':unittest.main()
