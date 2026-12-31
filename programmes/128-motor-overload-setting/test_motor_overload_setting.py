"""Tests for Motor Overload Relay Setting."""
import unittest
from motor_overload_setting import *  # noqa: F401,F403


class TestMotorOverloadSetting(unittest.TestCase):
    def test_main(self):
        self.assertTrue(overload_setting(100,dial_a=110)['dial_ok'])

    def test_edge(self):
        self.assertFalse(overload_setting(100,dial_a=130)['dial_ok'])


if __name__ == "__main__":
    unittest.main()
