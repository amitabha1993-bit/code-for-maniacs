import unittest
import request_id_tracing as m


class TestRequestIdTracing(unittest.TestCase):
    def test_generate_and_resolve(self):
        rid=m.new_request_id(); self.assertTrue(m.is_valid_request_id(rid))
        self.assertEqual(m.resolve_request_id("abc-12345"),"abc-12345")
        self.assertNotEqual(m.resolve_request_id("bad id!"),"bad id!")
    def test_sanitize(self):
        self.assertEqual(m.sanitize_for_log("a b\nc"),"a_b_c")
        with self.assertRaises(ValueError): m.propagation_headers("no")


if __name__ == '__main__':
    unittest.main()
