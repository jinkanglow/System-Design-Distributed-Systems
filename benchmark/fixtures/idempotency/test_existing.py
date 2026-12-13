import sqlite3,unittest
from ledger import initialize,charge,total
class ExistingTests(unittest.TestCase):
    def test_single_charge(self):
        c=sqlite3.connect(':memory:');initialize(c)
        self.assertEqual(charge(c,'one',10),10)
        self.assertEqual(total(c),10)
    def test_invalid_amount(self):
        c=sqlite3.connect(':memory:');initialize(c)
        with self.assertRaises(ValueError):charge(c,'x',0)
if __name__=='__main__':unittest.main()
