import unittest
from json_path_extractor import extract
class T(unittest.TestCase):
    def test_extract(self): self.assertEqual(extract({"a":[{"b":7}]},"a[0].b"),7)
    def test_default(self): self.assertEqual(extract({"a":1},"x.y","NA"),"NA")
if __name__=="__main__": unittest.main()
