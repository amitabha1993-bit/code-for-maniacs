import unittest
import token_bucket_rate_limit as m


class TestTokenBucketRateLimit(unittest.TestCase):
    def test_burst_then_refill(self):
        bucket=m.TokenBucket(capacity=3,refill_per_second=1)
        self.assertTrue(all(bucket.allow("u",0) for _ in range(3)))
        self.assertFalse(bucket.allow("u",0)); self.assertTrue(bucket.allow("u",1))
    def test_cost_and_wait(self):
        bucket=m.TokenBucket(10,2)
        self.assertTrue(bucket.allow("u",0,cost=10))
        self.assertEqual(bucket.wait_seconds("u",0,cost=4),2)


if __name__ == '__main__':
    unittest.main()
