"""Tests for Street Light Spacing Calculator."""
import unittest
from street_light_spacing import *  # noqa: F401,F403


class TestStreetLightSpacing(unittest.TestCase):
    def test_main(self):
        r=street_spacing(10,ratio=3,road_km=0.03); self.assertEqual(r['spacing_m'],30.0)

    def test_edge(self):
        with self.assertRaises(ValueError): street_spacing(0)


if __name__ == "__main__":
    unittest.main()
