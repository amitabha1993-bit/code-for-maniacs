import unittest
from csv_column_profiler import profile
class T(unittest.TestCase):
    def test_numeric(self):
        r=profile([{"q":2},{"q":4},{"q":None}],"q")
        self.assertEqual((r["missing"],r["mean"]),(1,3.0))
    def test_empty(self):
        with self.assertRaises(ValueError): profile([],"q")
if __name__=="__main__": unittest.main()
