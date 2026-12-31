import unittest
import response_envelope_builder as m


class TestResponseEnvelopeBuilder(unittest.TestCase):
    def test_success_and_error(self):
        self.assertTrue(m.is_success(m.success({"id":1},"r1")))
        e=m.error("not_found","missing",{"id":9},"r2")
        self.assertFalse(m.is_success(e)); self.assertEqual(e["error"]["details"]["id"],9)
    def test_paginated_meta(self):
        body=m.paginated([1,2],page=2,per_page=2,total=5)
        self.assertEqual(body["meta"]["total_pages"],3); self.assertTrue(body["meta"]["has_next"])
        with self.assertRaises(ValueError): m.paginated([],0,10,0)


if __name__ == '__main__':
    unittest.main()
