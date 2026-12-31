import unittest
from json_diff import diff
class T(unittest.TestCase):
    def test_diff(self):
        r=diff({"a":1,"b":2},{"a":9,"c":3})
        self.assertEqual(r["added"],{"c":3}); self.assertEqual(r["changed"]["a"]["new"],9)
    def test_same(self): self.assertEqual(diff({"a":[1]},{"a":[1]})["changed"],{})
if __name__=="__main__": unittest.main()
