"""Tests for Anomaly Detector Stats."""
import unittest
from anomaly_detector_stats import *  # noqa: F401,F403


class TestAnomaly(unittest.TestCase):
    def test_zscore_finds_spike(self):
        out=zscore_anomalies([10,11,9,10,11,10,9,10,11,10,100],threshold=2.5)
        self.assertEqual([a["index"] for a in out],[10])
    def test_iqr(self):
        out=iqr_anomalies([1,2,3,4,5,6,7,100])
        self.assertEqual([a["value"] for a in out],[100])
    def test_rolling_and_flat(self):
        series=[10,11,10,11,10,11,10,11,50]
        self.assertEqual(rolling_anomalies(series,window=8,threshold=3)[0]["index"],8)
        self.assertEqual(zscore_anomalies([5,5,5]),[])


if __name__=="__main__":
    unittest.main()
