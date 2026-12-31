import unittest
import session_cookie_signer as m


class TestSessionCookieSigner(unittest.TestCase):
    def test_roundtrip(self):
        cookie=m.sign_session("demo-secret",{"user":"ada"},now=1000)
        self.assertEqual(m.verify_session("demo-secret",cookie,now=1500),{"user":"ada"})
    def test_tamper_and_expiry(self):
        cookie=m.sign_session("demo-secret",{"user":"ada"},now=1000)
        with self.assertRaises(ValueError): m.verify_session("demo-secret",cookie[:-2]+"aa",now=1100)
        with self.assertRaises(ValueError): m.verify_session("demo-secret",cookie,now=1000+7200)


if __name__ == '__main__':
    unittest.main()
