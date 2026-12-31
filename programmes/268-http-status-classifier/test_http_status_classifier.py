import unittest
import http_status_classifier as m


class TestHttpStatusClassifier(unittest.TestCase):
    def test_categories(self):
        self.assertEqual(m.classify(201)["category"],"success")
        self.assertEqual(m.classify(404)["reason"],"Not Found"); self.assertTrue(m.classify(503)["is_error"])
    def test_retry(self):
        self.assertTrue(m.should_retry(429,1)); self.assertFalse(m.should_retry(429,3)); self.assertFalse(m.should_retry(400,1))
        with self.assertRaises(ValueError): m.classify(99)


if __name__ == '__main__':
    unittest.main()
