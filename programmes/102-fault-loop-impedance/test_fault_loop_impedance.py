"""Tests for Fault Loop Impedance Checker."""
import unittest
from fault_loop_impedance import *  # noqa: F401,F403


class TestFaultLoopImpedance(unittest.TestCase):
    def test_main(self):
        self.assertTrue(check_zs(0.2,0.2,16,'B')['ok'])

    def test_edge(self):
        self.assertFalse(check_zs(1.0,1.0,32,'D')['ok'])


if __name__ == "__main__":
    unittest.main()
