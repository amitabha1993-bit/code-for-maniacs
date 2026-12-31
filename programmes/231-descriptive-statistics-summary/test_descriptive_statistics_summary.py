import unittest
from descriptive_statistics_summary import describe
class T(unittest.TestCase):
    def test_describe(self):
        r=describe([2,4,6]); self.assertEqual(r["mean"],4.0); self.assertEqual(r["median"],4.0)
    def test_empty(self):
        with self.assertRaises(ValueError): describe([])
if __name__=="__main__": unittest.main()
