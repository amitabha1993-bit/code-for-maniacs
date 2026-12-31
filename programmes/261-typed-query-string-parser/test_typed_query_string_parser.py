import unittest
import typed_query_string_parser as m


class TestTypedQueryStringParser(unittest.TestCase):
    def test_types(self):
        values,errors=m.parse_typed("page=2&active=yes&tag=a&tag=b&q=hi",{"page":int,"active":bool,"tag":list,"q":str})
        self.assertEqual(errors,{}); self.assertEqual(values,{"page":2,"active":True,"tag":["a","b"],"q":"hi"})
    def test_errors_and_defaults(self):
        values,errors=m.parse_typed("page=abc&ratio=1.5",{"page":int,"ratio":float})
        self.assertIn("page",errors); self.assertEqual(m.with_defaults(values,{"page":1}),{"page":1,"ratio":1.5})


if __name__ == '__main__':
    unittest.main()
