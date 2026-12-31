import unittest
from rank_within_group import rank_within
class T(unittest.TestCase):
    def test_dense(self):
        r=rank_within([{"g":"A","v":10},{"g":"A","v":20},{"g":"A","v":20}],"g","v")
        self.assertEqual([x["rank"] for x in r],[1,1,2])
    def test_groups(self):
        r=rank_within([{"g":"A","v":1},{"g":"B","v":1}],"g","v")
        self.assertEqual([x["rank"] for x in r],[1,1])
if __name__=="__main__": unittest.main()
