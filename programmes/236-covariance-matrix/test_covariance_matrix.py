import unittest
from covariance_matrix import covariance_matrix
class T(unittest.TestCase):
    def test_cov(self):
        r=covariance_matrix({"x":[1,2,3],"y":[2,4,6]})
        self.assertAlmostEqual(r["x"]["y"],4/3); self.assertAlmostEqual(r["x"]["x"],2/3)
    def test_unequal(self):
        with self.assertRaises(ValueError): covariance_matrix({"x":[1,2],"y":[1]})
if __name__=="__main__": unittest.main()
