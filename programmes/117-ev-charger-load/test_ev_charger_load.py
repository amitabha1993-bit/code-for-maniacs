"""Tests for EV Charger Load Calculator."""
import unittest
from ev_charger_load import *  # noqa: F401,F403


class TestEvChargerLoad(unittest.TestCase):
    def test_main(self):
        self.assertTrue(ev_load([7.4],50,100)['within_sanction'])

    def test_edge(self):
        self.assertFalse(ev_load([50,50],80,100)['within_sanction'])


if __name__ == "__main__":
    unittest.main()
