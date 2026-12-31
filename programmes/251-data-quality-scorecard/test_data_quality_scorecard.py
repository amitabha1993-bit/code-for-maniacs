import unittest
from data_quality_scorecard import scorecard
class T(unittest.TestCase):
    def test_perfect(self):
        r=scorecard([{"id":1,"q":5},{"id":2,"q":6}],["id","q"],{"q":(0,10)},"id")
        self.assertEqual(r["score"],100.0); self.assertEqual(r["grade"],"A")
    def test_poor(self):
        r=scorecard([{"id":1,"q":999},{"id":1,"q":None}],["id","q"],{"q":(0,10)},"id")
        self.assertLess(r["score"],75)
if __name__=="__main__": unittest.main()
