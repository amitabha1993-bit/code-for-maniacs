import unittest
import signed_url_expiry as m


class TestSignedUrlExpiry(unittest.TestCase):
    def test_sign_verify(self):
        url=m.sign_url("demo-secret","https://files.example.com/report.pdf",now=1000,ttl=600)
        self.assertEqual(m.verify_url("demo-secret",url,now=1200),(True,"ok"))
    def test_expired_and_tampered(self):
        url=m.sign_url("demo-secret","https://files.example.com/report.pdf",now=1000,ttl=600)
        self.assertEqual(m.verify_url("demo-secret",url,now=9999)[1],"expired")
        tampered=url.replace("report.pdf","other.pdf")
        self.assertEqual(m.verify_url("demo-secret",tampered,now=1200)[1],"bad signature")


if __name__ == '__main__':
    unittest.main()
