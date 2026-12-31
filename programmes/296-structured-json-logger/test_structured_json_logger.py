import unittest
import structured_json_logger as m


class TestStructuredJsonLogger(unittest.TestCase):
    def test_format(self):
        import json
        record=json.loads(m.format_log("info","started","2026-01-01T00:00:00Z",port=8000))
        self.assertEqual(record["level"],"INFO"); self.assertEqual(record["port"],8000)
    def test_min_level(self):
        logger=m.JsonLogger(min_level="WARNING")
        self.assertIsNone(logger.log("INFO","skip","t")); self.assertIsNotNone(logger.log("ERROR","boom","t"))
        self.assertEqual(len(logger.lines),1)


if __name__ == '__main__':
    unittest.main()
