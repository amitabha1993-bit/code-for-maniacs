import unittest
from linear_trend_forecast import forecast
class T(unittest.TestCase):
    def test_trend(self):
        r=forecast([10,12,14],2); self.assertEqual(r["slope"],2.0); self.assertEqual(r["forecast"],[16.0,18.0])
    def test_short(self):
        with self.assertRaises(ValueError): forecast([1])
if __name__=="__main__": unittest.main()
