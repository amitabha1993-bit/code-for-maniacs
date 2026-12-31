"""Tests for Decision Tree Stump."""
import unittest
from decision_tree_stump import *  # noqa: F401,F403


class TestStump(unittest.TestCase):
    def test_perfect_split(self):
        m=DecisionStump().fit([[1,5],[2,5],[9,5],[10,5]],[0,0,1,1])
        self.assertEqual(m.feature_,0); self.assertEqual(m.predict([[0,5],[99,5]]),[0,1])
    def test_pure_labels(self):
        m=DecisionStump().fit([[1],[2]],[7,7]); self.assertEqual(m.predict([[5]]),[7])


if __name__=="__main__":
    unittest.main()
