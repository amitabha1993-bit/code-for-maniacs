"""Tests for Switchgear Maintenance Due Checker."""
import unittest
from switchgear_maintenance_due import *  # noqa: F401,F403


class TestSwitchgearMaintenanceDue(unittest.TestCase):
    def test_main(self):
        self.assertTrue(maintenance_due(12000,2)['due'])

    def test_edge(self):
        self.assertFalse(maintenance_due(100,1)['due'])


if __name__ == "__main__":
    unittest.main()
