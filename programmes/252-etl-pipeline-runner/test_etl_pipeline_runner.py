import unittest
from etl_pipeline_runner import run_pipeline
class T(unittest.TestCase):
    def test_pipeline(self):
        r=run_pipeline([1,2,3],[("keep",lambda xs:[x for x in xs if x>1])])
        self.assertTrue(r["ok"]); self.assertEqual(r["data"],[2,3])
    def test_failure(self):
        r=run_pipeline([1],[("boom",lambda xs:1/0)])
        self.assertFalse(r["ok"]); self.assertEqual(r["failed_stage"],"boom")
if __name__=="__main__": unittest.main()
