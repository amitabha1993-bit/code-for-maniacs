import unittest
from cohort_retention_matrix import retention
class T(unittest.TestCase):
    def test_retention(self):
        r=retention([{"user":1,"cohort":"Jan","period":0},{"user":2,"cohort":"Jan","period":0},
                     {"user":1,"cohort":"Jan","period":1}])
        self.assertEqual(r["Jan"][1]["rate"],0.5)
    def test_bad_period(self):
        with self.assertRaises(ValueError): retention([{"user":1,"cohort":"J","period":-1}])
if __name__=="__main__": unittest.main()
