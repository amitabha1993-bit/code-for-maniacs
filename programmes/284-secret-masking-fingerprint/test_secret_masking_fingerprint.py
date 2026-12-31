import unittest
import secret_masking_fingerprint as m


class TestSecretMaskingFingerprint(unittest.TestCase):
    def test_mask(self):
        masked=m.mask("sk_demo_1234567890")
        self.assertTrue(masked.startswith("sk_d")); self.assertNotIn("123456",masked)
        self.assertEqual(m.mask("abc"),"***")
    def test_fingerprint_and_equal(self):
        self.assertEqual(m.fingerprint("x"),m.fingerprint("x")); self.assertNotEqual(m.fingerprint("x"),m.fingerprint("y"))
        self.assertTrue(m.safe_equal("a","a")); self.assertFalse(m.safe_equal(None,"a"))
        self.assertNotIn("123456",str(m.describe_secret("key","sk_demo_123456")))


if __name__ == '__main__':
    unittest.main()
