import unittest
from full_outer_join_tables import full_outer_join
class T(unittest.TestCase):
    def test_outer(self):
        r=full_outer_join([{"id":1,"n":"a"}],[{"id":2,"amt":5}],"id")
        self.assertEqual(len(r),2); self.assertIsNone(r[0]["amt"]); self.assertIsNone(r[1]["n"])
    def test_matched(self): self.assertEqual(len(full_outer_join([{"id":1}],[{"id":1,"a":2}],"id")),1)
if __name__=="__main__": unittest.main()
