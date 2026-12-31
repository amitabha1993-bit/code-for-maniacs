import unittest
from anti_join_tables import anti_join
class T(unittest.TestCase):
    def test_anti(self): self.assertEqual(anti_join([{"id":1},{"id":2}],[{"id":1}],"id"),[{"id":2}])
    def test_all_matched(self): self.assertEqual(anti_join([{"id":1}],[{"id":1}],"id"),[])
if __name__=="__main__": unittest.main()
