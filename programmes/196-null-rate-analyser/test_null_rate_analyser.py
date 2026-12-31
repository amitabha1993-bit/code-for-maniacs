import unittest
from null_rate_analyser import null_rates
class T(unittest.TestCase):
    def test_rates(self):
        r=null_rates([{"a":1,"b":None},{"a":None,"b":2}])
        self.assertEqual(r["columns"]["a"]["rate"],0.5)
    def test_empty(self):
        with self.assertRaises(ValueError): null_rates([])
if __name__=="__main__": unittest.main()
