import unittest
import url_normalizer as m


class TestUrlNormalizer(unittest.TestCase):
    def test_canonical(self):
        self.assertEqual(m.normalize("HTTPS://Example.COM:443/a/../b?z=1&a=2#frag"),"https://example.com/b?a=2&z=1")
    def test_keeps_nondefault_port(self):
        self.assertEqual(m.normalize("http://example.com:8080/x/"),"http://example.com:8080/x/")
        with self.assertRaises(ValueError): m.normalize("/relative/path")


if __name__ == '__main__':
    unittest.main()
