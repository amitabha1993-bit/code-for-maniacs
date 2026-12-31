import unittest
import content_negotiation as m


class TestContentNegotiation(unittest.TestCase):
    def test_q_values(self):
        self.assertEqual(m.negotiate("text/html;q=0.5, application/json",["text/html","application/json"]),"application/json")
    def test_wildcard_and_none(self):
        self.assertEqual(m.negotiate("text/*",["application/json","text/plain"]),"text/plain")
        self.assertIsNone(m.negotiate("image/png",["text/html"]))
        self.assertEqual(m.parse_accept("a/b;q=2"),[("a/b",1.0)])


if __name__ == '__main__':
    unittest.main()
