"""Tests for Isolation Forest Lite."""
import unittest
from isolation_forest_lite import *  # noqa: F401,F403


class TestIsoForest(unittest.TestCase):
    def test_outlier_scores_higher(self):
        X=[[float(i%5),float((i*7)%5)] for i in range(60)]
        m=IsolationForestLite(n_trees=200,sample_size=32,seed=1).fit(X)
        normal,outlier=m.score_samples([[2,2],[100,100]])
        self.assertGreater(outlier,normal); self.assertGreater(outlier,0.55)
    def test_predict_labels(self):
        X=[[float(i%4)] for i in range(40)]
        m=IsolationForestLite(seed=2).fit(X)
        self.assertEqual(m.predict([[100.0]],threshold=0.55),[-1])


if __name__=="__main__":
    unittest.main()
