import unittest
import fixed_window_rate_headers as m


class TestFixedWindowRateHeaders(unittest.TestCase):
    def test_headers(self):
        limiter=m.FixedWindowLimiter(2,60)
        allowed,headers=limiter.check("u",10)
        self.assertTrue(allowed); self.assertEqual(headers["X-RateLimit-Remaining"],"1"); self.assertEqual(headers["X-RateLimit-Reset"],"60")
    def test_blocked_then_new_window(self):
        limiter=m.FixedWindowLimiter(1,60)
        limiter.check("u",10); allowed,headers=limiter.check("u",20)
        self.assertFalse(allowed); self.assertEqual(headers["Retry-After"],"40")
        self.assertTrue(limiter.check("u",61)[0])


if __name__ == '__main__':
    unittest.main()
