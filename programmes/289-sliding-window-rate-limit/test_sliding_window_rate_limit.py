import unittest
import sliding_window_rate_limit as m


class TestSlidingWindowRateLimit(unittest.TestCase):
    def test_limit_and_recovery(self):
        limiter=m.SlidingWindowLimiter(limit=3,window_seconds=60)
        self.assertTrue(all(limiter.allow("u",t) for t in (0,10,20)))
        self.assertFalse(limiter.allow("u",30)); self.assertEqual(limiter.retry_after("u",30),30)
        self.assertTrue(limiter.allow("u",61))
    def test_keys_isolated(self):
        limiter=m.SlidingWindowLimiter(1,60)
        self.assertTrue(limiter.allow("a",0)); self.assertTrue(limiter.allow("b",0))
        self.assertEqual(limiter.remaining("a",0),0)


if __name__ == '__main__':
    unittest.main()
