import unittest
from outlier_zscore_detector import zscore_outliers
class T(unittest.TestCase):
    def test_outlier(self): self.assertEqual(zscore_outliers([10]*20+[100],2.0)["outliers"],[100])
    def test_constant(self): self.assertEqual(zscore_outliers([5,5,5])["outliers"],[])
if __name__=="__main__": unittest.main()
