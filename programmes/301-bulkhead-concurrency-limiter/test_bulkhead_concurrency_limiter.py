import unittest
import bulkhead_concurrency_limiter as m


class TestBulkheadConcurrencyLimiter(unittest.TestCase):
    def test_per_tenant_cap(self):
        bulk=m.Bulkhead(global_limit=10,per_tenant_limit=2)
        self.assertTrue(bulk.acquire("a")); self.assertTrue(bulk.acquire("a"))
        self.assertFalse(bulk.acquire("a")); self.assertTrue(bulk.acquire("b"))
    def test_slot_releases(self):
        bulk=m.Bulkhead(1,1)
        with bulk.slot("a"): self.assertEqual(bulk.stats()["active"],1)
        self.assertEqual(bulk.stats()["active"],0)
        with self.assertRaises(ValueError): bulk.release("a")


if __name__ == '__main__':
    unittest.main()
