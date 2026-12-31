import unittest
import memoize_ttl_decorator as m


class TestMemoizeTtlDecorator(unittest.TestCase):
    def test_caches_until_ttl(self):
        now=[0.0]; calls=[]
        @m.memoize_ttl(ttl=10,clock=lambda:now[0])
        def double(x): calls.append(x); return x*2
        self.assertEqual(double(3),6); self.assertEqual(double(3),6); self.assertEqual(len(calls),1)
        now[0]=20; self.assertEqual(double(3),6); self.assertEqual(len(calls),2)
    def test_stats_and_clear(self):
        @m.memoize_ttl(ttl=60)
        def add(a,b=0): return a+b
        add(1,b=2); add(1,b=2)
        self.assertEqual(add.cache_stats()["hits"],1)
        add.cache_clear(); self.assertEqual(add.cache_stats()["size"],0)


if __name__ == '__main__':
    unittest.main()
