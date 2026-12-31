import unittest
import cache_key_builder as m


class TestCacheKeyBuilder(unittest.TestCase):
    def test_query_order_irrelevant(self):
        a=m.build_key("GET","https://EXAMPLE.com/items?b=2&a=1")
        b=m.build_key("get","https://example.com/items?a=1&b=2")
        self.assertEqual(a,b)
    def test_vary_and_body(self):
        en=m.build_key("GET","https://x.test/",{"Accept-Language":"en"},vary=["Accept-Language"])
        fr=m.build_key("GET","https://x.test/",{"accept-language":"fr"},vary=["Accept-Language"])
        self.assertNotEqual(en,fr)
        self.assertNotEqual(m.build_key("POST","https://x.test/",body="a"),m.build_key("POST","https://x.test/",body="b"))


if __name__ == '__main__':
    unittest.main()
