import unittest
from percentile_calculator import percentile, percentiles
class T(unittest.TestCase):
    def test_pct(self):
        self.assertEqual(percentile([1,2,3,4],50),2.5)
        self.assertEqual(percentile([1,2,3,4],100),4.0)
    def test_bad(self):
        with self.assertRaises(ValueError): percentile([1],101)
if __name__=="__main__": unittest.main()
