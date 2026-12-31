import unittest
from csv_type_inferrer import infer_type, infer_schema
class T(unittest.TestCase):
    def test_types(self):
        self.assertEqual(infer_type(["1","2"]),"int"); self.assertEqual(infer_type(["1","2.5"]),"float")
    def test_schema(self): self.assertEqual(infer_schema([{"d":"2026-01-01"}])["d"],"date")
if __name__=="__main__": unittest.main()
