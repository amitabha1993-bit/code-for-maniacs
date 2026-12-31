"""Tests for PDF Page Splitter Logic."""
import unittest
from pdf_page_splitter_logic import *  # noqa: F401,F403


class TestSplit(unittest.TestCase):
    def test_parse_ranges(self):
        self.assertEqual(parse_page_range("1-3,5,8-",10),[1,2,3,5,8,9,10])
        self.assertEqual(parse_page_range("3,3,1",5),[3,1])
    def test_out_of_range(self):
        with self.assertRaises(ValueError): parse_page_range("11",10)
    def test_plan_and_chunks(self):
        plan=plan_page_split(20,["1-5","8"])
        self.assertEqual(plan[0]["pages"],[1,2,3,4,5]); self.assertIn("1-5",plan[0]["output"])
        self.assertEqual(chunk_pages(7,3),[[1,2,3],[4,5,6],[7]])


if __name__=="__main__":
    unittest.main()
