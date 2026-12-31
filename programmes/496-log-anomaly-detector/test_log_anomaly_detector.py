"""Tests for Log Anomaly Detector."""
import unittest
from log_anomaly_detector import *  # noqa: F401,F403


class TestLogAnomaly(unittest.TestCase):
    LINES=([f"2027-01-01 10:0{i}:00 INFO request ok" for i in range(6)]+
           [f"2027-01-01 11:0{i}:00 ERROR database timeout {i}" for i in range(5)]+
           ["2027-01-01 11:30:00 INFO recovered"])
    def test_spike_detection(self):
        spikes=detect_error_spikes(self.LINES,rate_threshold=0.2,min_errors=3)
        self.assertEqual(len(spikes),1); self.assertEqual(spikes[0]["hour"],11)
    def test_parse_and_top_errors(self):
        self.assertEqual(parse_log_line(self.LINES[0])["level"],"INFO")
        self.assertIsNone(parse_log_line("garbage"))
        top=top_error_messages(self.LINES)
        self.assertEqual(top[0][1],5)


if __name__=="__main__":
    unittest.main()
