"""Tests for Motor Full Load Current Calculator."""
import unittest
from motor_full_load_current import *  # noqa: F401,F403


class TestMotorFullLoadCurrent(unittest.TestCase):
    def test_main(self):
        r=flc(10,415,1.0,1.0); self.assertAlmostEqual(r['flc_a'],13.91,places=1)

    def test_edge(self):
        with self.assertRaises(ValueError): flc(0)


if __name__ == "__main__":
    unittest.main()
