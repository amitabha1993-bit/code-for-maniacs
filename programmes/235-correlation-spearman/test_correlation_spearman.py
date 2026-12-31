import unittest
from correlation_spearman import spearman
class T(unittest.TestCase):
    def test_monotonic(self): self.assertEqual(spearman([1,5,9],[2,3,100])["rho"],1.0)
    def test_ties(self): self.assertEqual(spearman([10,20,20],[1,2,3])["x_ranks"],[1.0,2.5,2.5])
if __name__=="__main__": unittest.main()
