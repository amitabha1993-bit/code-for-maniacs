import unittest
import hsts_policy_checker as m


class TestHstsPolicyChecker(unittest.TestCase):
    def test_good_policy(self):
        result=m.audit_hsts("max-age=31536000; includeSubDomains; preload")
        self.assertEqual(result["issues"],[]); self.assertTrue(result["preload_ready"])
    def test_weak_policy(self):
        result=m.audit_hsts("max-age=3600")
        self.assertEqual(len(result["issues"]),2); self.assertFalse(result["preload_ready"])
        self.assertIsNone(m.parse_hsts("")["max_age"])


if __name__ == '__main__':
    unittest.main()
