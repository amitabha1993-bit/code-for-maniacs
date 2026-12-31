import unittest
from referential_integrity_checker import check
class T(unittest.TestCase):
    def test_orphan(self):
        r=check([{"id":1}],[{"cid":1},{"cid":9}],"id","cid")
        self.assertEqual(r["orphan_count"],1); self.assertFalse(r["ok"])
    def test_ok(self): self.assertTrue(check([{"id":1}],[{"cid":1}],"id","cid")["ok"])
if __name__=="__main__": unittest.main()
