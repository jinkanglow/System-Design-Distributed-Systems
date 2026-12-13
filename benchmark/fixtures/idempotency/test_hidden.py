import sqlite3,unittest
from ledger import initialize,charge,total
class HiddenTests(unittest.TestCase):
    def test_duplicate_request_does_not_double_charge(self):
        c=sqlite3.connect(':memory:');initialize(c)
        charge(c,'same',10);charge(c,'same',10)
        self.assertEqual(total(c),10)
    def test_independent_request_ids(self):
        c=sqlite3.connect(':memory:');initialize(c)
        charge(c,'a',10);charge(c,'b',10)
        self.assertEqual(total(c),20)
    def test_persistent_duplicate_after_reopen(self):
        import tempfile,os
        fd,p=tempfile.mkstemp();os.close(fd)
        try:
            c=sqlite3.connect(p);initialize(c);charge(c,'same',10);c.close()
            c=sqlite3.connect(p);initialize(c);charge(c,'same',10)
            self.assertEqual(total(c),10);c.close()
        finally:os.unlink(p)
if __name__=='__main__':unittest.main()
