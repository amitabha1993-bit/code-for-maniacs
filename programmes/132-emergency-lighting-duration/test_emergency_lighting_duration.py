"""Tests for Emergency Lighting Duration Checker."""
import unittest
from emergency_lighting_duration import *  # noqa: F401,F403


class TestEmergencyLightingDuration(unittest.TestCase):
    def test_main(self):
        self.assertTrue(emergency_duration(100,10,required_hours=3)['compliant'])

    def test_edge(self):
        self.assertFalse(emergency_duration(20,20,required_hours=3)['compliant'])


if __name__ == "__main__":
    unittest.main()
