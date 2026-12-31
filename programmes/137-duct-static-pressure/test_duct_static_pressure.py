"""Tests for Duct Static Pressure Estimator."""
import unittest
from duct_static_pressure import *  # noqa: F401,F403


class TestDuctStaticPressure(unittest.TestCase):
    def test_main(self):
        r=duct_pressure(100,0,friction_pa_per_m=1.0); self.assertEqual(r['pressure_drop_pa'],100.0)

    def test_edge(self):
        with self.assertRaises(ValueError): duct_pressure(0,10)


if __name__ == "__main__":
    unittest.main()
