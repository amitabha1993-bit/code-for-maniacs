"""Tests for VFD Energy Savings (Affinity Laws)."""
import unittest
from vfd_energy_savings import *  # noqa: F401,F403


class TestVfdEnergySavings(unittest.TestCase):
    def test_main(self):
        r=vfd_savings(100,0.5,vfd_eff=1.0); self.assertAlmostEqual(r['new_power_kw'],12.5)

    def test_edge(self):
        with self.assertRaises(ValueError): vfd_savings(45,1.5)


if __name__ == "__main__":
    unittest.main()
