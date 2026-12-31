"""Tests for Fuse Rating Selector."""
import unittest
from fuse_rating_selector import *  # noqa: F401,F403


class TestFuseRatingSelector(unittest.TestCase):
    def test_main(self):
        self.assertEqual(select_fuse(30)['fuse_a'],32)

    def test_edge(self):
        self.assertEqual(select_fuse(32,motor=True)['fuse_a'],40)


if __name__ == "__main__":
    unittest.main()
