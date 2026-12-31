"""Tests for EV Connector Compatibility Checker."""
import unittest
from ev_connector_compatibility import *  # noqa: F401,F403


class TestEvConnectorCompatibility(unittest.TestCase):
    def test_main(self):
        self.assertEqual(compatible('CCS2','CCS2',120,150)['max_power_kw'],120)

    def test_edge(self):
        self.assertFalse(compatible('CHAdeMO','CCS2',50,150)['compatible'])


if __name__ == "__main__":
    unittest.main()
