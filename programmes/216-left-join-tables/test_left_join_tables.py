import unittest
from left_join_tables import left_join
class T(unittest.TestCase):
    def test_left(self):
        r=left_join([{"id":1},{"id":2}],[{"id":1,"amt":5}],"id")
        self.assertEqual(len(r),2); self.assertIsNone(r[1]["amt"])
    def test_match(self): self.assertEqual(left_join([{"id":1}],[{"id":1,"a":9}],"id")[0]["a"],9)
if __name__=="__main__": unittest.main()
