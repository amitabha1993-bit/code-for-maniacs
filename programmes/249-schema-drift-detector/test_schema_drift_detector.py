import unittest
from schema_drift_detector import drift
class T(unittest.TestCase):
    def test_drift(self):
        r=drift({"id":"int","amt":"float"},{"id":"str","city":"str"})
        self.assertEqual(r["added"],["city"]); self.assertIn("id",r["type_changed"])
    def test_no_drift(self): self.assertFalse(drift({"a":"int"},{"a":"int"})["has_drift"])
if __name__=="__main__": unittest.main()
