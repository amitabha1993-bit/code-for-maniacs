import unittest
import dotenv_parser as m


class TestDotenvParser(unittest.TestCase):
    def test_parse(self):
        values,warnings=m.parse_dotenv('export A=1\nB="hello\\nworld"\nC=plain # comment\n# note\nD=\'single\'')
        self.assertEqual(values,{"A":"1","B":"hello\nworld","C":"plain","D":"single"}); self.assertEqual(warnings,[])
    def test_warnings(self):
        values,warnings=m.parse_dotenv("A=1\nA=2\nBROKEN")
        self.assertEqual(values["A"],"2"); self.assertEqual(len(warnings),2)


if __name__ == '__main__':
    unittest.main()
