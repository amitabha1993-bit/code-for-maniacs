import unittest
from top_n_per_group import top_n
class T(unittest.TestCase):
    def test_top(self):
        r=top_n([{"c":"K","v":5},{"c":"K","v":9},{"c":"K","v":1}],"c","v",2)
        self.assertEqual([x["v"] for x in r["K"]],[9,5])
    def test_bad_n(self):
        with self.assertRaises(ValueError): top_n([],"c","v",0)
if __name__=="__main__": unittest.main()
