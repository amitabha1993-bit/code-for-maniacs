import unittest
import tls_cert_expiry_checker as m


class TestTlsCertExpiryChecker(unittest.TestCase):
    def test_status(self):
        result=m.cert_status("2026-01-01T00:00:00Z","2027-01-01T00:00:00Z","2026-12-20T00:00:00Z")
        self.assertEqual(result["status"],"renew_soon"); self.assertTrue(result["renew"])
        self.assertEqual(m.cert_status("2025-01-01T00:00:00Z","2026-01-01T00:00:00Z","2026-06-01T00:00:00Z")["status"],"expired")
    def test_hostname(self):
        self.assertTrue(m.hostname_matches("api.example.com",["*.example.com"]))
        self.assertFalse(m.hostname_matches("deep.api.example.com",["*.example.com"]))
        self.assertTrue(m.hostname_matches("example.com",["example.com"]))


if __name__ == '__main__':
    unittest.main()
