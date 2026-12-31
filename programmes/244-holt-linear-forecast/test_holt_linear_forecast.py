import unittest
from holt_linear_forecast import forecast
class T(unittest.TestCase):
    def test_trend_up(self):
        r=forecast([10,12,14,16],0.8,0.5,2)
        self.assertGreater(r["forecast"][1],r["forecast"][0]); self.assertGreater(r["trend"],0)
    def test_bad(self):
        with self.assertRaises(ValueError): forecast([1],0.5,0.3)
if __name__=="__main__": unittest.main()
