"""Tests for PDF Text Extractor Logic."""
import unittest
from pdf_text_extractor_logic import *  # noqa: F401,F403


import zlib
class TestPDFText(unittest.TestCase):
    def test_tj_and_escapes(self):
        out=extract_text_from_content_stream(r"BT (Hello \(World\)) Tj (Line two) Tj ET")
        self.assertIn("Hello (World)",out); self.assertIn("Line two",out)
    def test_tj_array_spacing(self):
        out=extract_text_from_content_stream(r"[(Hello) -300 (World)] TJ")
        self.assertEqual(out,"Hello World")
    def test_flate_pdf_bytes(self):
        content=zlib.compress(b"BT (Compressed text) Tj ET")
        pdf=b"%PDF-1.4\n1 0 obj stream\n"+content+b"\nendstream endobj"
        self.assertIn("Compressed text",extract_text_from_pdf_bytes(pdf))


if __name__=="__main__":
    unittest.main()
