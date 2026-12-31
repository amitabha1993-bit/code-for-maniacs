"""Tests for Cable Jointing Materials Estimator."""
import unittest
from cable_jointing_materials import *  # noqa: F401,F403


class TestCableJointingMaterials(unittest.TestCase):
    def test_main(self):
        self.assertEqual(jointing_materials(3,2,16)['lugs'],6)

    def test_edge(self):
        with self.assertRaises(ValueError): jointing_materials(0,2,16)


if __name__ == "__main__":
    unittest.main()
