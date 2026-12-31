import unittest
from schema_inference_records import infer
class T(unittest.TestCase):
    def test_infer(self):
        r=infer([{"id":1,"amt":9},{"id":2,"amt":9.5}])
        self.assertEqual(r["amt"]["types"],["float"])
    def test_nullable(self): self.assertTrue(infer([{"a":1},{}])["a"]["nullable"])
if __name__=="__main__": unittest.main()
