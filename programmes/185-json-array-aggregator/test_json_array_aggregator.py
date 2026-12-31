import unittest
from json_array_aggregator import aggregate
class T(unittest.TestCase):
    def test_group(self):
        r=aggregate([{"c":"K","a":10},{"c":"K","a":20}],"a","c")
        self.assertEqual(r["K"]["mean"],15.0)
    def test_missing(self):
        with self.assertRaises(ValueError): aggregate([{"x":1}],"a")
if __name__=="__main__": unittest.main()
