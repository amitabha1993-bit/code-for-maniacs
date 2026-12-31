import unittest
from forecast_error_metrics import metrics
class T(unittest.TestCase):
    def test_metrics(self):
        r=metrics([100,100],[90,110]); self.assertEqual(r["mae"],10.0); self.assertEqual(r["bias"],0.0)
    def test_mismatch(self):
        with self.assertRaises(ValueError): metrics([1],[1,2])
if __name__=="__main__": unittest.main()
