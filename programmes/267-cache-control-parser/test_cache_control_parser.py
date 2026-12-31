import unittest
import cache_control_parser as m


class TestCacheControlParser(unittest.TestCase):
    def test_parse_and_fresh(self):
        self.assertEqual(m.parse_cache_control("public, max-age=60")["max-age"],"60")
        self.assertTrue(m.freshness("max-age=60",30)["fresh"]); self.assertFalse(m.freshness("max-age=60",90)["fresh"])
    def test_shared_rules(self):
        self.assertFalse(m.freshness("private, max-age=60",0,shared=True)["storable"])
        self.assertTrue(m.freshness("s-maxage=10, max-age=999",5,shared=True)["fresh"])
        self.assertFalse(m.freshness("no-store",0)["storable"])


if __name__ == '__main__':
    unittest.main()
