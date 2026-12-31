import unittest
from inner_join_tables import inner_join
class T(unittest.TestCase):
    def test_join(self):
        r=inner_join([{"id":1},{"id":2}],[{"id":1,"amt":5},{"id":1,"amt":6}],"id")
        self.assertEqual(len(r),2)
    def test_no_match(self): self.assertEqual(inner_join([{"id":1}],[{"id":2}],"id"),[])
if __name__=="__main__": unittest.main()
