import unittest
from analytics_report_builder import build_report
class T(unittest.TestCase):
    def test_report(self):
        r=build_report([{"c":"K","a":100},{"c":"D","a":50}],"c","a")
        self.assertIn("| K | 1 | 100.00 |",r); self.assertIn("Top c: **K**",r)
    def test_empty(self):
        with self.assertRaises(ValueError): build_report([],"c","a")
if __name__=="__main__": unittest.main()
