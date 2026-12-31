import unittest
from funnel_conversion_analyser import funnel
class T(unittest.TestCase):
    def test_funnel(self):
        r=funnel([("visit",1000),("signup",400),("pay",100)])
        self.assertEqual(r[1]["step_conversion"],0.4); self.assertEqual(r[2]["overall_conversion"],0.1)
    def test_bad(self):
        with self.assertRaises(ValueError): funnel([("only",1)])
if __name__=="__main__": unittest.main()
