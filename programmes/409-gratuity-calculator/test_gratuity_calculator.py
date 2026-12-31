"""Tests for 409 Gratuity Calculator."""
import unittest

from gratuity_calculator import gratuity
class T(unittest.TestCase):
    def test_gratuity(self):
        r = gratuity(50000, 10); self.assertAlmostEqual(r["gratuity"], 288461.54, places=2)
    def test_ineligible_and_cap(self):
        self.assertEqual(gratuity(50000, 4)["gratuity"], 0.0)
        self.assertTrue(gratuity(200000, 30)["capped"])


if __name__ == "__main__":
    unittest.main()
