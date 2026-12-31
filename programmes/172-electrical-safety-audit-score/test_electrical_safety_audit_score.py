"""Tests for Electrical Safety Audit Score."""
import unittest
from electrical_safety_audit_score import *  # noqa: F401,F403


class TestElectricalSafetyAuditScore(unittest.TestCase):
    def test_main(self):
        self.assertEqual(audit_score([('a',10,True)])['score_percent'],100.0)

    def test_edge(self):
        self.assertIn('b', audit_score([('a',10,True),('b',10,False)])['failed_items'])


if __name__ == "__main__":
    unittest.main()
