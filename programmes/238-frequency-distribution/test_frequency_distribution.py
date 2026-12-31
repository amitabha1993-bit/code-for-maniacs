import unittest
from frequency_distribution import frequency
class T(unittest.TestCase):
    def test_freq(self):
        r=frequency(["a","b","a"]); self.assertEqual(r[0]["count"],2)
        self.assertEqual(r[-1]["cumulative_share"],1.0)
    def test_empty(self):
        with self.assertRaises(ValueError): frequency([])
if __name__=="__main__": unittest.main()
