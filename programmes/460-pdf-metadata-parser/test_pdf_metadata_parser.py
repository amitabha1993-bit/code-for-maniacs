"""Tests for PDF Metadata Parser."""
import unittest
from pdf_metadata_parser import *  # noqa: F401,F403


class TestPDFMeta(unittest.TestCase):
    PDF=b"%PDF-1.7\n<< /Title (Quarterly Report) /Author (Amitabha Chakraborty) /Producer (Test) >>\n/Type /Page /Type /Pages /Type /Page"
    def test_info(self):
        info=parse_pdf_info(self.PDF)
        self.assertEqual(info["Title"],"Quarterly Report")
        self.assertEqual(info["Author"],"Amitabha Chakraborty")
        self.assertEqual(info["version"],"1.7"); self.assertFalse(info["encrypted"])
    def test_page_count_excludes_pages_node(self):
        self.assertEqual(count_pages(self.PDF),2)


if __name__=="__main__":
    unittest.main()
