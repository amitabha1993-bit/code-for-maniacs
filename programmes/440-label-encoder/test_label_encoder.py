"""Tests for Label Encoder."""
import unittest
from label_encoder import *  # noqa: F401,F403


class TestLE(unittest.TestCase):
    def test_roundtrip(self):
        e=LabelEncoder(); codes=e.fit_transform(["dog","cat","dog","bird"])
        self.assertEqual(e.classes_,["bird","cat","dog"])
        self.assertEqual(e.inverse_transform(codes),["dog","cat","dog","bird"])
    def test_unseen_raises(self):
        e=LabelEncoder().fit(["a"])
        with self.assertRaises(ValueError): e.transform(["b"])


if __name__=="__main__":
    unittest.main()
