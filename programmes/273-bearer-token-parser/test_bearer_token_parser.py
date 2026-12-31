import unittest
import bearer_token_parser as m


class TestBearerTokenParser(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(m.parse_bearer("bearer abcDEF123._-"),"abcDEF123._-")
        self.assertEqual(m.build_bearer("tok12345"),"Bearer tok12345")
    def test_rejects(self):
        for bad in ("", "Basic abc", "Bearer short", "Bearer has space in it!!"):
            with self.assertRaises(ValueError): m.parse_bearer(bad)
        self.assertNotIn("cDEF",m.redact_bearer("Bearer abcDEF123456"))


if __name__ == '__main__':
    unittest.main()
