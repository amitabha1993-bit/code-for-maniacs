"""Tests for LED Retrofit Payback Calculator."""
import unittest
from led_retrofit_payback import *  # noqa: F401,F403


class TestLedRetrofitPayback(unittest.TestCase):
    def test_main(self):
        r=led_retrofit(10,100,50,hours_per_day=10,days=100,rate=10,led_cost_each=500); self.assertEqual(r['saved_kwh_year'],500.0)

    def test_edge(self):
        with self.assertRaises(ValueError): led_retrofit(10,36,72)


if __name__ == "__main__":
    unittest.main()
