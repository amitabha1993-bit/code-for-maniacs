import unittest
from seasonal_naive_forecast import forecast
class T(unittest.TestCase):
    def test_seasonal(self): self.assertEqual(forecast([1,2,3,4,5,6],3,4)["forecast"],[4.0,5.0,6.0,4.0])
    def test_short(self):
        with self.assertRaises(ValueError): forecast([1,2],7)
if __name__=="__main__": unittest.main()
