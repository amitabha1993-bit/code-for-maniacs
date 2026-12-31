import unittest
from moving_average_forecast import forecast
class T(unittest.TestCase):
    def test_forecast(self): self.assertEqual(forecast([10,12,14,16],3,2)["forecast"],[14.0,14.0])
    def test_short(self):
        with self.assertRaises(ValueError): forecast([1,2],3)
if __name__=="__main__": unittest.main()
