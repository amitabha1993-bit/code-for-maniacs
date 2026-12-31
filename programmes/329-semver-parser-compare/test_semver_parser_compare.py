import unittest
import semver_parser_compare as m


class TestSemverParserCompare(unittest.TestCase):
    def test_compare(self):
        self.assertEqual(m.compare("1.2.3","1.2.4"),-1)
        self.assertEqual(m.compare("1.0.0","1.0.0-alpha"),1)
        self.assertEqual(m.compare("1.0.0-alpha.1","1.0.0-alpha.beta"),-1)
        self.assertEqual(m.compare("v2.0.0+build5","2.0.0"),0)
    def test_bump_and_invalid(self):
        self.assertEqual(m.bump("1.2.3","minor"),"1.3.0"); self.assertEqual(m.bump("1.2.3","major"),"2.0.0")
        with self.assertRaises(ValueError): m.parse("1.2")


if __name__ == '__main__':
    unittest.main()
