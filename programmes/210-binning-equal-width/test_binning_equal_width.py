import unittest
from binning_equal_width import equal_width_bins
class T(unittest.TestCase):
    def test_bins(self):
        r=equal_width_bins([0,10,20,30,40],4); self.assertEqual(r["counts"],[1,1,1,2])
    def test_constant(self): self.assertEqual(equal_width_bins([5,5])["counts"],[2])
if __name__=="__main__": unittest.main()
