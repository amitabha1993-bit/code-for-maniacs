"""Tests for Solar Shadow Loss Estimator."""
import unittest
from solar_shadow_loss import *  # noqa: F401,F403


class TestSolarShadowLoss(unittest.TestCase):
    def test_main(self):
        self.assertEqual(shadow_loss(1000,0,0.5)['loss_kwh'],0.0)

    def test_edge(self):
        with self.assertRaises(ValueError): shadow_loss(1000,2,0.5)


if __name__ == "__main__":
    unittest.main()
