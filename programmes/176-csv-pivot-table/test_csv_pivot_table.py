import unittest
from csv_pivot_table import pivot
class T(unittest.TestCase):
    def test_sum(self):
        r=pivot([{"r":"E","p":"A","v":10},{"r":"E","p":"A","v":2}],"r","p","v")
        self.assertEqual(r["E"]["A"],12.0)
    def test_mean_bad(self):
        self.assertEqual(pivot([{"r":"E","p":"A","v":10},{"r":"E","p":"A","v":20}],"r","p","v","mean")["E"]["A"],15.0)
        with self.assertRaises(ValueError): pivot([],"r","p","v","median")
if __name__=="__main__": unittest.main()
