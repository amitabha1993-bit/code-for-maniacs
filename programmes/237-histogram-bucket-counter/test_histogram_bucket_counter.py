import unittest
from histogram_bucket_counter import histogram
class T(unittest.TestCase):
    def test_hist(self):
        r=histogram([1,2,2,7,9],bin_width=3)
        self.assertEqual([b["count"] for b in r["bins"]],[3,0,2])
    def test_constant(self): self.assertEqual(histogram([5,5])["bins"][0]["count"],2)
if __name__=="__main__": unittest.main()
