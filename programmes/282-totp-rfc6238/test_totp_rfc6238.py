import unittest
import totp_rfc6238 as m


class TestTotpRfc6238(unittest.TestCase):
    def test_rfc_vector(self):
        # RFC 6238 test secret "12345678901234567890" in base32, T=59 -> 94287082 (8 digits)
        self.assertEqual(m.totp("GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ",59,digits=8),"94287082")
    def test_verify_window(self):
        secret="JBSWY3DPEHPK3PXP"
        code=m.totp(secret,100000)
        self.assertTrue(m.verify_totp(secret,code,100000+25))
        self.assertFalse(m.verify_totp(secret,"000000" if code!="000000" else "111111",100000))


if __name__ == '__main__':
    unittest.main()
