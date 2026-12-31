import unittest
import ssrf_url_guard as m


class TestSsrfUrlGuard(unittest.TestCase):
    def test_public_ok(self):
        self.assertTrue(m.is_safe_url("https://example.com/path"))
        self.assertTrue(m.is_safe_url("http://8.8.8.8/dns"))
    def test_internal_blocked(self):
        for url in ("http://127.0.0.1/admin","http://169.254.169.254/latest/meta-data/",
                    "http://10.0.0.5/","http://localhost:8000/","file:///etc/passwd",
                    "https://example.com:22/","http://[::1]/"):
            self.assertFalse(m.is_safe_url(url),url)


if __name__ == '__main__':
    unittest.main()
