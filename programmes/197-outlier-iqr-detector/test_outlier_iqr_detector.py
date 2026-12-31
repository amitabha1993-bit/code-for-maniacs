import unittest
from outlier_iqr_detector import iqr_outliers
class T(unittest.TestCase):
    def test_outlier(self): self.assertEqual(iqr_outliers([10,11,12,11,10,12,100])["outliers"],[100])
    def test_small(self):
        with self.assertRaises(ValueError): iqr_outliers([1,2])
if __name__=="__main__": unittest.main()
