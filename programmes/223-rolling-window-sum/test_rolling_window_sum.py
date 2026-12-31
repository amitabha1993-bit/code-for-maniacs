import unittest
from rolling_window_sum import rolling_sum
class T(unittest.TestCase):
    def test_sum(self): self.assertEqual(rolling_sum([10,20,30,40],3),[None,None,60.0,90.0])
    def test_window1(self): self.assertEqual(rolling_sum([5,6],1),[5.0,6.0])
if __name__=="__main__": unittest.main()
