import unittest
from semi_join_tables import semi_join
class T(unittest.TestCase):
    def test_semi(self): self.assertEqual(semi_join([{"id":1},{"id":2}],[{"id":1},{"id":1}],"id"),[{"id":1}])
    def test_none(self): self.assertEqual(semi_join([{"id":1}],[{"id":9}],"id"),[])
if __name__=="__main__": unittest.main()
