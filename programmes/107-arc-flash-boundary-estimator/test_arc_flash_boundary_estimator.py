"""Tests for Arc Flash Boundary Estimator."""
import unittest
from arc_flash_boundary_estimator import *  # noqa: F401,F403


class TestArcFlashBoundaryEstimator(unittest.TestCase):
    def test_main(self):
        self.assertGreater(arc_flash(40,0.5)['incident_energy_cal_cm2'], arc_flash(10,0.1)['incident_energy_cal_cm2'])

    def test_edge(self):
        with self.assertRaises(ValueError): arc_flash(0,0.2)


if __name__ == "__main__":
    unittest.main()
