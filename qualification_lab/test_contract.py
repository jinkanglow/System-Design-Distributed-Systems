import os,sqlite3,tempfile,unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ledger import apply
class LedgerContract(unittest.TestCase):
 def test_one_payment(self):
  with tempfile.TemporaryDirectory() as d:
   db=os.path.join(d,'ledger.db');self.assertEqual(apply(db,'m','a',100),100)
 def test_duplicate_request_does_not_double_charge(self):
  with tempfile.TemporaryDirectory() as d:
   db=os.path.join(d,'ledger.db');apply(db,'m','a',100);self.assertEqual(apply(db,'m','a',100),100)
 def test_same_key_different_merchant_is_distinct(self):
  with tempfile.TemporaryDirectory() as d:
   db=os.path.join(d,'ledger.db');apply(db,'m1','a',100);self.assertEqual(apply(db,'m2','a',100),200)
 def test_reopen_keeps_deduplication(self):
  with tempfile.TemporaryDirectory() as d:
   db=os.path.join(d,'ledger.db');apply(db,'m','a',100);self.assertEqual(apply(db,'m','a',100),100)
if __name__=='__main__':unittest.main()
