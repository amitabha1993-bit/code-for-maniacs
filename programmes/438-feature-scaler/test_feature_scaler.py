"""Tests for Feature Scaler."""
import unittest
from feature_scaler import *  # noqa: F401,F403


class TestScaler(unittest.TestCase):
    def test_minmax(self):
        rows=FeatureScaler("minmax").fit_transform([[0,10],[5,20],[10,30]])
        self.assertEqual(rows[0],[0.0,0.0]); self.assertEqual(rows[2],[1.0,1.0])
    def test_standard_and_inverse(self):
        s=FeatureScaler("standard"); rows=s.fit_transform([[1],[2],[3]])
        self.assertAlmostEqual(sum(r[0] for r in rows),0.0,places=9)
        self.assertAlmostEqual(s.inverse_transform(rows)[1][0],2.0,places=9)
    def test_constant_column(self):
        self.assertEqual(FeatureScaler().fit_transform([[5],[5]]),[[0.0],[0.0]])


if __name__=="__main__":
    unittest.main()
