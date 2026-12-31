import unittest
import cors_policy_checker as m


class TestCorsPolicyChecker(unittest.TestCase):
    def test_origins(self):
        allowed=["https://app.example.com","*.example.org"]
        self.assertTrue(m.origin_allowed("https://app.example.com",allowed))
        self.assertTrue(m.origin_allowed("https://api.example.org",allowed))
        self.assertFalse(m.origin_allowed("https://evil.test",allowed))
    def test_preflight_and_headers(self):
        ok,_=m.check_preflight("https://app.example.com","PUT","Content-Type,X-Id",["https://app.example.com"],["PUT"],["content-type","x-id"])
        self.assertTrue(ok)
        h=m.cors_headers("https://app.example.com",["*"],allow_credentials=True)
        self.assertEqual(h["Access-Control-Allow-Origin"],"https://app.example.com")


if __name__ == '__main__':
    unittest.main()
