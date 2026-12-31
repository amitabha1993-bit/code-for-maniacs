import unittest
from rolling_window_mean import rolling_mean
class T(unittest.TestCase):
    def test_rolling(self): self.assertEqual(rolling_mean([1,2,3,4],3),[None,None,2.0,3.0])
    def test_min_periods(self): self.assertEqual(rolling_mean([2,4],3,1),[2.0,3.0])
if __name__=="__main__": unittest.main()
