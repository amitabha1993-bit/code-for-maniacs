import unittest
from changepoint_mean_shift import changepoint
class T(unittest.TestCase):
    def test_shift(self):
        r=changepoint([10,10,11,10,30,31,30,29]); self.assertEqual(r["index"],4)
    def test_short(self):
        with self.assertRaises(ValueError): changepoint([1,2,3],2)
if __name__=="__main__": unittest.main()
