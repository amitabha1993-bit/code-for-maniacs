import unittest
from groupby_aggregation import groupby
class T(unittest.TestCase):
    def test_group(self):
        r=groupby([{"c":"K","a":10},{"c":"K","a":20}],"c",{"a":"sum"})
        self.assertEqual(r["K"]["a_sum"],30.0)
    def test_bad_agg(self):
        with self.assertRaises(ValueError): groupby([],"c",{"a":"median"})
if __name__=="__main__": unittest.main()
