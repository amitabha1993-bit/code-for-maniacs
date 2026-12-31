import unittest
from exponential_smoothing_forecast import forecast
class T(unittest.TestCase):
    def test_forecast(self): self.assertEqual(forecast([10,20],0.5)["level"],15.0)
    def test_bad_alpha(self):
        with self.assertRaises(ValueError): forecast([1],0)
if __name__=="__main__": unittest.main()
