import unittest
import cookie_parser_builder as m


class TestCookieParserBuilder(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(m.parse_cookies('a=1; session="xyz"; theme=dark'),{"a":"1","session":"xyz","theme":"dark"})
    def test_build_rules(self):
        c=m.build_cookie("session","abc",max_age=3600)
        self.assertIn("HttpOnly",c); self.assertIn("Max-Age=3600",c)
        with self.assertRaises(ValueError): m.build_cookie("s","v",secure=False,same_site="None")


if __name__ == '__main__':
    unittest.main()
