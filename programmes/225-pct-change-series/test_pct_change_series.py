import unittest
from pct_change_series import pct_change
class T(unittest.TestCase):
    def test_change(self):
        r=pct_change([100,110,99]); self.assertIsNone(r[0]); self.assertAlmostEqual(r[1],10.0)
    def test_zero_prev(self): self.assertEqual(pct_change([0,5]),[None,None])
if __name__=="__main__": unittest.main()
