import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate import validate
class PackageTest(unittest.TestCase):
    def test_structure(self):self.assertEqual(validate(),[])
    def test_rejects_missing_skills(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:self.assertTrue(validate(Path(d)))
if __name__=='__main__':unittest.main()
