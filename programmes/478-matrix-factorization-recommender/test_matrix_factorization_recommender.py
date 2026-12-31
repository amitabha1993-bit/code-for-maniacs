"""Tests for Matrix Factorization Recommender."""
import unittest
from matrix_factorization_recommender import *  # noqa: F401,F403


class TestMF(unittest.TestCase):
    def test_learns_pattern(self):
        triples=[("a","x",5),("a","y",1),("b","x",5),("b","y",1),("b","z",5),("c","x",1),("c","y",5),("c","z",1)]
        m=MatrixFactorization(epochs=80).fit(triples)
        self.assertGreater(m.predict("a","z"),m.predict("a","y"))
    def test_recommend_excludes_seen(self):
        triples=[("a","x",5),("b","x",5),("b","z",4)]
        m=MatrixFactorization().fit(triples)
        recs=m.recommend("a",["x","z"],seen={"x"})
        self.assertEqual([i for i,_ in recs],["z"])


if __name__=="__main__":
    unittest.main()
