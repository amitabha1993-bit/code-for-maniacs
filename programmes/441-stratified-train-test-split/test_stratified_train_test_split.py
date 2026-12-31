"""Tests for Stratified Train Test Split."""
import unittest
from stratified_train_test_split import *  # noqa: F401,F403


class TestSplit(unittest.TestCase):
    def test_stratified_ratio(self):
        X=list(range(40)); y=[0]*20+[1]*20
        Xtr,Xte,ytr,yte=train_test_split(X,y,0.25,seed=1)
        self.assertEqual(len(Xte),10); self.assertEqual(yte.count(0),5); self.assertEqual(yte.count(1),5)
        self.assertEqual(sorted(Xtr+Xte),X)
    def test_deterministic(self):
        a=train_test_split(list(range(20)),[0]*10+[1]*10,seed=5)
        b=train_test_split(list(range(20)),[0]*10+[1]*10,seed=5)
        self.assertEqual(a,b)


if __name__=="__main__":
    unittest.main()
