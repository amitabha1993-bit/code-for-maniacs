import unittest
from skewness_kurtosis import shape
class T(unittest.TestCase):
    def test_right_skew(self): self.assertGreater(shape([1,1,1,2,3,10])["skewness"],0.5)
    def test_symmetric(self): self.assertAlmostEqual(shape([1,2,3,4,5])["skewness"],0.0,places=9)
if __name__=="__main__": unittest.main()
