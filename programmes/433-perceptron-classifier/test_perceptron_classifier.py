"""Tests for Perceptron Classifier."""
import unittest
from perceptron_classifier import *  # noqa: F401,F403


class TestPerceptron(unittest.TestCase):
    def test_separable_converges(self):
        m=Perceptron().fit([[0,0],[0,1],[5,5],[6,5]],[-1,-1,1,1])
        self.assertEqual(m.mistakes_[-1],0); self.assertEqual(m.predict([[0,0],[9,9]]),[-1,1])
    def test_accepts_zero_one_labels(self):
        m=Perceptron().fit([[0],[1],[9],[10]],[0,0,1,1])
        self.assertEqual(m.predict([[0],[10]]),[-1,1])


if __name__=="__main__":
    unittest.main()
