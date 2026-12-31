"""Tests for Cross Validation Splitter."""
import unittest
from cross_validation_splitter import *  # noqa: F401,F403


class TestCV(unittest.TestCase):
    def test_coverage(self):
        splits=kfold_indices(10,5)
        tests=sorted(i for _,t in splits for i in t); self.assertEqual(tests,list(range(10)))
        self.assertTrue(all(len(tr)==8 for tr,_ in splits))
    def test_stratified_balance(self):
        y=[0]*10+[1]*10
        for _,test in stratified_kfold(y,5,seed=1):
            self.assertEqual(sum(1 for i in test if y[i]==0),2)
            self.assertEqual(sum(1 for i in test if y[i]==1),2)


if __name__=="__main__":
    unittest.main()
