"""Tests for 389 Inventory ABC Analysis."""
import unittest

from inventory_abc_analysis import abc_analysis
class T(unittest.TestCase):
    def test_classes(self):
        items = [{"name":"x","annual_value":700},{"name":"y","annual_value":200},{"name":"z","annual_value":100}]
        r = abc_analysis(items)
        self.assertEqual([i["class"] for i in r], ["A","B","C"])
    def test_sorted_and_empty(self):
        self.assertEqual(abc_analysis([{"name":"a","annual_value":1},{"name":"b","annual_value":9}])[0]["name"], "b")
        self.assertEqual(abc_analysis([]), [])


if __name__ == "__main__":
    unittest.main()
