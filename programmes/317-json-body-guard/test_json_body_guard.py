import unittest
import json_body_guard as m


class TestJsonBodyGuard(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(m.parse_json_body('{"a":[1,2,{"b":"x"}]}'),{"a":[1,2,{"b":"x"}]})
    def test_rejects(self):
        with self.assertRaises(ValueError): m.parse_json_body('{"a":"'+("x"*50)+'"}',max_string=10)
        deep="1"
        for _ in range(30): deep='{"a":'+deep+'}'
        with self.assertRaises(ValueError): m.parse_json_body(deep)
        with self.assertRaises(ValueError): m.parse_json_body("not json")


if __name__ == '__main__':
    unittest.main()
