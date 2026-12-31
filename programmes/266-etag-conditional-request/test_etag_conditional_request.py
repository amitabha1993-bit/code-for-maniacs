import unittest
import etag_conditional_request as m


class TestEtagConditionalRequest(unittest.TestCase):
    def test_etag_match(self):
        etag=m.make_etag("hello")
        self.assertTrue(m.if_none_match(etag,etag)); self.assertTrue(m.if_none_match(etag,"*"))
        self.assertFalse(m.if_none_match(etag,m.make_etag("other")))
    def test_status(self):
        etag=m.make_etag(b"body")
        self.assertEqual(m.conditional_status(etag,"GET",if_none=etag),304)
        self.assertEqual(m.conditional_status(etag,"PUT",if_match_header='"stale"'),412)
        self.assertEqual(m.conditional_status(etag,"GET"),200)


if __name__ == '__main__':
    unittest.main()
