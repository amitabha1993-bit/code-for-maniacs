import unittest
import http_header_parser as m


class TestHttpHeaderParser(unittest.TestCase):
    def test_case_and_duplicates(self):
        h=m.parse_headers("Content-Type: application/json\r\nX-Tag: a\r\nx-tag: b")
        self.assertEqual(h.get("content-type"),"application/json"); self.assertEqual(h.get_all("X-TAG"),["a","b"])
    def test_malformed(self):
        with self.assertRaises(ValueError): m.parse_headers("not a header")
        self.assertIn("host",m.parse_headers("Host: example.test"))


if __name__ == '__main__':
    unittest.main()
