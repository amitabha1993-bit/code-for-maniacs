import unittest, statistics
from standard_scaler_zscore import standard_scale
class T(unittest.TestCase):
    def test_scale(self):
        r=standard_scale([2,4,6]); self.assertAlmostEqual(statistics.mean(r["scaled"]),0.0,places=9)
    def test_constant(self): self.assertEqual(standard_scale([5,5])["scaled"],[0.0,0.0])
if __name__=="__main__": unittest.main()
