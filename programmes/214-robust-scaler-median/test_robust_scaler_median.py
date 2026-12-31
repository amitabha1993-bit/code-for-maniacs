import unittest
from robust_scaler_median import robust_scale
class T(unittest.TestCase):
    def test_scale(self):
        r=robust_scale([1,2,3,4,5]); self.assertEqual(r["scaled"][2],0.0)
    def test_constant(self): self.assertEqual(robust_scale([3,3])["iqr"],0.0)
if __name__=="__main__": unittest.main()
