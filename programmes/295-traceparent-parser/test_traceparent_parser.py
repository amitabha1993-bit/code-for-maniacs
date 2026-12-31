import unittest
import traceparent_parser as m


class TestTraceparentParser(unittest.TestCase):
    def test_parse_build(self):
        header="00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
        parsed=m.parse_traceparent(header)
        self.assertTrue(parsed["sampled"]); self.assertEqual(m.build_traceparent(parsed["trace_id"],parsed["span_id"]),header)
    def test_child_and_invalid(self):
        header=m.new_trace(); child=m.child_span(header)
        self.assertEqual(m.parse_traceparent(child)["trace_id"],m.parse_traceparent(header)["trace_id"])
        with self.assertRaises(ValueError): m.parse_traceparent("00-"+"0"*32+"-"+"1"*16+"-01")


if __name__ == '__main__':
    unittest.main()
