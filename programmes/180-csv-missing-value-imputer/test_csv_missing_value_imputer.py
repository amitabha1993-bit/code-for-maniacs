import unittest
from csv_missing_value_imputer import impute
class T(unittest.TestCase):
    def test_mean(self): self.assertEqual(impute([{"q":10},{"q":None},{"q":20}],"q")[1]["q"],15.0)
    def test_mode_constant(self):
        self.assertEqual(impute([{"c":"A"},{"c":"A"},{"c":""}],"c","mode")[2]["c"],"A")
        self.assertEqual(impute([{"c":None}],"c","constant","X")[0]["c"],"X")
if __name__=="__main__": unittest.main()
