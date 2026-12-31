import unittest
import lru_ttl_cache as m


class TestLruTtlCache(unittest.TestCase):
    def test_lru_eviction(self):
        cache=m.LruTtlCache(max_size=2,ttl=1000)
        cache.put("a",1,0); cache.put("b",2,0); cache.get("a",1); cache.put("c",3,1)
        self.assertIsNone(cache.get("b",2)); self.assertEqual(cache.get("a",2),1)
        self.assertEqual(cache.stats()["evictions"],1)
    def test_ttl_expiry(self):
        cache=m.LruTtlCache(ttl=10); cache.put("a",1,now=0)
        self.assertEqual(cache.get("a",now=5),1); self.assertIsNone(cache.get("a",now=20))


if __name__ == '__main__':
    unittest.main()
