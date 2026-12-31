"""Tests for Step & Touch Voltage Checker."""
import unittest
from step_touch_voltage import *  # noqa: F401,F403


class TestStepTouchVoltage(unittest.TestCase):
    def test_main(self):
        r=step_touch(); self.assertGreater(r['tolerable_step_v'], r['tolerable_touch_v'])

    def test_edge(self):
        with self.assertRaises(ValueError): step_touch(body_kg=60)


if __name__ == "__main__":
    unittest.main()
