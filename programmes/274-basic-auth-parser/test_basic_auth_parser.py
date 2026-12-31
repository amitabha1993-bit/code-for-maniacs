import unittest
import basic_auth_parser as m


class TestBasicAuthParser(unittest.TestCase):
    def test_roundtrip_colon_password(self):
        header=m.build_basic("ada","p:a:ss")
        self.assertEqual(m.parse_basic(header),("ada","p:a:ss"))
    def test_check(self):
        header=m.build_basic("ada","secret-example")
        self.assertTrue(m.check_basic(header,"ada","secret-example"))
        self.assertFalse(m.check_basic(header,"ada","wrong"))
        with self.assertRaises(ValueError): m.parse_basic("Basic !!!")


if __name__ == '__main__':
    unittest.main()
