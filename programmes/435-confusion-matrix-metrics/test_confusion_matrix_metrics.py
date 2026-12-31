"""Tests for Confusion Matrix Metrics."""
import unittest
from confusion_matrix_metrics import *  # noqa: F401,F403


class TestCM(unittest.TestCase):
    def test_matrix(self):
        labels,m=confusion_matrix([1,1,0,0],[1,0,0,0])
        self.assertEqual(labels,[0,1]); self.assertEqual(m,[[2,0],[1,1]])
    def test_report_values(self):
        r=classification_report([1,1,0,0],[1,0,0,0])
        self.assertAlmostEqual(r["accuracy"],0.75); self.assertAlmostEqual(r[1]["recall"],0.5)
        self.assertAlmostEqual(r[1]["precision"],1.0)


if __name__=="__main__":
    unittest.main()
