import unittest
import sql_injection_scanner as m


class TestSqlInjectionScanner(unittest.TestCase):
    def test_attacks(self):
        self.assertEqual(m.scan("1 UNION SELECT password FROM users")["level"],"high")
        self.assertTrue(m.is_suspicious("x' OR '1'='1"))
    def test_clean(self):
        self.assertEqual(m.scan("Ada Lovelace, Kolkata")["level"],"clean")
        self.assertFalse(m.is_suspicious("select a colour please"))


if __name__ == '__main__':
    unittest.main()
