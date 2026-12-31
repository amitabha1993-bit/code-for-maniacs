import unittest
from fixed_width_parser import parse
class T(unittest.TestCase):
    def test_parse(self):
        r=parse(["001PEN  "],[("id",0,3),("name",3,8)])
        self.assertEqual(r,[ {"id":"001","name":"PEN"}])
    def test_bad_spec(self):
        with self.assertRaises(ValueError): parse(["x"],[("a",2,2)])
if __name__=="__main__": unittest.main()
