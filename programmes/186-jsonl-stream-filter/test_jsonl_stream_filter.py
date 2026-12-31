import unittest
from jsonl_stream_filter import filter_jsonl
class T(unittest.TestCase):
    def test_filter(self):
        r=filter_jsonl(['{"s":"ok"}','oops','{"s":"no"}'],"s","ok")
        self.assertEqual((r["kept"],r["errors"]),(1,1))
    def test_blank(self): self.assertEqual(filter_jsonl([""," "],"s","ok")["errors"],0)
if __name__=="__main__": unittest.main()
