import unittest
import hotp_counter_otp as m


class TestHotpCounterOtp(unittest.TestCase):
    def test_rfc4226_vectors(self):
        secret="GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
        self.assertEqual(m.hotp(secret,0),"755224"); self.assertEqual(m.hotp(secret,1),"287082")
    def test_resync(self):
        secret="JBSWY3DPEHPK3PXP"
        code=m.hotp(secret,7)
        self.assertEqual(m.verify_hotp(secret,code,next_counter=5,lookahead=5),8)
        self.assertIsNone(m.verify_hotp(secret,"000000" if code!="000000" else "111111",5))


if __name__ == '__main__':
    unittest.main()
