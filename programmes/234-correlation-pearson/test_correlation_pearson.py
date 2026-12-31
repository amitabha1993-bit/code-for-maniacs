import unittest
from correlation_pearson import pearson
class T(unittest.TestCase):
    def test_perfect(self): self.assertEqual(pearson([1,2,3],[2,4,6])["r"],1.0)
    def test_negative(self): self.assertEqual(pearson([1,2,3],[6,4,2])["direction"],"negative")
if __name__=="__main__": unittest.main()
