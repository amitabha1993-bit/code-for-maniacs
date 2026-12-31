"""Tests for Topic Clusterer."""
import unittest
from topic_clusterer import *  # noqa: F401,F403


class TestTopics(unittest.TestCase):
    DOCS=["cat dog pet animal care","dog puppy pet food","stock market money bank","bank loan money finance rates"]
    def test_separates_topics(self):
        out=cluster_topics(self.DOCS,2,seed=1)
        labels=out["labels"]
        self.assertEqual(labels[0],labels[1]); self.assertEqual(labels[2],labels[3])
        self.assertNotEqual(labels[0],labels[2])
    def test_top_terms_present(self):
        out=cluster_topics(self.DOCS,2,seed=1)
        all_terms=[t for topic in out["topics"] for t in topic["top_terms"]]
        self.assertTrue(any(t in all_terms for t in ["pet","money","bank","dog"]))


if __name__=="__main__":
    unittest.main()
