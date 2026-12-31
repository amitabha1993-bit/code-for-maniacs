import unittest
from binning_quantile import quantile_bins
class T(unittest.TestCase):
    def test_quartiles(self):
        r=quantile_bins(list(range(1,101)),4); self.assertEqual(sum(r["counts"]),100)
        self.assertTrue(all(20<=c<=30 for c in r["counts"]))
    def test_small(self):
        with self.assertRaises(ValueError): quantile_bins([1,2],4)
if __name__=="__main__": unittest.main()
