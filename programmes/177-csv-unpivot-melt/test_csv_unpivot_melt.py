import unittest
from csv_unpivot_melt import melt
class T(unittest.TestCase):
    def test_melt(self):
        r=melt([{"id":1,"jan":10,"feb":12}],["id"],["jan","feb"])
        self.assertEqual(r[1],{"id":1,"variable":"feb","value":12})
    def test_missing(self):
        with self.assertRaises(ValueError): melt([{"id":1}],["id"],["jan"])
if __name__=="__main__": unittest.main()
