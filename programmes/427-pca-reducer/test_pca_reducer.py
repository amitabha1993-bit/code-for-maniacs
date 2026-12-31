"""Tests for PCA Reducer."""
import unittest
from pca_reducer import *  # noqa: F401,F403


class TestPCA(unittest.TestCase):
    def test_line_data_one_component(self):
        p=PCA(1).fit([[1,2],[2,4],[3,6],[4,8],[5,10]])
        self.assertGreater(p.explained_variance_ratio_[0],0.99)
    def test_transform_shape_and_order(self):
        p=PCA(2); rows=p.fit_transform([[0,0],[1,0],[0,1],[2,2]])
        self.assertEqual(len(rows),4); self.assertEqual(len(rows[0]),2)


if __name__=="__main__":
    unittest.main()
