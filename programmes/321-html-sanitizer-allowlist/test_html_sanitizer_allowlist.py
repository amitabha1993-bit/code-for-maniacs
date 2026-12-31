import unittest
import html_sanitizer_allowlist as m


class TestHtmlSanitizerAllowlist(unittest.TestCase):
    def test_keeps_safe_markup(self):
        self.assertEqual(m.sanitize("<p>Hello <b>Ada</b></p>"),"<p>Hello <b>Ada</b></p>")
    def test_strips_attacks(self):
        out=m.sanitize('<script>alert(1)</script><a href="javascript:evil()" onclick="x()">link</a><img src=x onerror=evil()>')
        self.assertNotIn("script",out); self.assertNotIn("javascript:",out); self.assertNotIn("onerror",out)
        self.assertIn("link",out)


if __name__ == '__main__':
    unittest.main()
