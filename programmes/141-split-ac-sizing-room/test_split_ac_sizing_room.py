"""Tests for Split AC Room Sizing."""
import unittest
from split_ac_sizing_room import *  # noqa: F401,F403


class TestSplitAcSizingRoom(unittest.TestCase):
    def test_main(self):
        self.assertGreater(ac_sizing(300)['tons'], ac_sizing(120)['tons'])

    def test_edge(self):
        with self.assertRaises(ValueError): ac_sizing(0)


if __name__ == "__main__":
    unittest.main()
