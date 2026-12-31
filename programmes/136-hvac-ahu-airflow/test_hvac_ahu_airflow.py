"""Tests for AHU Airflow Calculator."""
import unittest
from hvac_ahu_airflow import *  # noqa: F401,F403


class TestHvacAhuAirflow(unittest.TestCase):
    def test_main(self):
        r=ahu_airflow(12.1,10); self.assertAlmostEqual(r['airflow_m3_s'],1.0,places=2)

    def test_edge(self):
        with self.assertRaises(ValueError): ahu_airflow(0)


if __name__ == "__main__":
    unittest.main()
