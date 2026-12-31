"""Tests for SVM Margin Classifier."""
import unittest
from svm_margin_classifier import *  # noqa: F401,F403


class TestSVM(unittest.TestCase):
    def test_separates(self):
        m=LinearSVM().fit([[0,0],[1,0],[9,9],[10,9]],[-1,-1,1,1])
        self.assertEqual(m.predict([[0,0],[10,10]]),[-1,1])
    def test_margin_signs(self):
        m=LinearSVM().fit([[0],[2],[8],[10]],[-1,-1,1,1])
        s=m.decision_function([[0],[10]]); self.assertLess(s[0],0); self.assertGreater(s[1],0)


if __name__=="__main__":
    unittest.main()
