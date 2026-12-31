import unittest
import file_upload_validator as m


class TestFileUploadValidator(unittest.TestCase):
    def test_valid_png(self):
        result=m.validate_upload("photo final.png",b"\x89PNG\r\n\x1a\nrest")
        self.assertTrue(result["ok"]); self.assertEqual(result["safe_name"],"photo_final.png")
    def test_spoofed_and_oversize(self):
        self.assertFalse(m.validate_upload("evil.png",b"#!/bin/sh")["ok"])
        self.assertFalse(m.validate_upload("a.pdf",b"%PDF"+b"x"*100,max_bytes=10)["ok"])
        self.assertFalse(m.validate_upload("a.exe",b"MZ")["ok"])


if __name__ == '__main__':
    unittest.main()
