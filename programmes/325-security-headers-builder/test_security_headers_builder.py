import unittest
import security_headers_builder as m


class TestSecurityHeadersBuilder(unittest.TestCase):
    def test_defaults(self):
        headers=m.build_headers()
        self.assertEqual(headers["X-Content-Type-Options"],"nosniff")
        self.assertEqual(m.missing_headers(headers),[])
    def test_override_remove_injection(self):
        headers=m.build_headers(overrides={"X-Frame-Options":"SAMEORIGIN"},remove=["Permissions-Policy"])
        self.assertEqual(headers["X-Frame-Options"],"SAMEORIGIN"); self.assertNotIn("Permissions-Policy",headers)
        with self.assertRaises(ValueError): m.build_headers(overrides={"X-Test":"a\r\nInjected: 1"})


if __name__ == '__main__':
    unittest.main()
