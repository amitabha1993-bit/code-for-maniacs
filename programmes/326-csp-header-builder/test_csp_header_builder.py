import unittest
import csp_header_builder as m


class TestCspHeaderBuilder(unittest.TestCase):
    def test_build_parse(self):
        header=m.build_csp({"default-src":["'self'"],"img-src":["'self'","data:"]})
        self.assertEqual(m.parse_csp(header)["img-src"],["'self'","data:"])
    def test_audit(self):
        self.assertEqual(m.audit_csp(m.build_csp(m.STRICT)),[])
        warnings=m.audit_csp("script-src 'unsafe-inline' *")
        self.assertGreaterEqual(len(warnings),3)


if __name__ == '__main__':
    unittest.main()
