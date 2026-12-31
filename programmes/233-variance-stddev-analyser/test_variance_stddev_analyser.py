import unittest
from variance_stddev_analyser import analyse
class T(unittest.TestCase):
    def test_variance(self):
        r=analyse([2,4,6]); self.assertAlmostEqual(r["population_variance"],8/3)
    def test_small(self):
        with self.assertRaises(ValueError): analyse([1])
if __name__=="__main__": unittest.main()
