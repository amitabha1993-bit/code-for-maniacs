"""Tests for One-Hot Encoder."""
import unittest
from one_hot_encoder import *  # noqa: F401,F403


class TestOHE(unittest.TestCase):
    def test_encoding(self):
        e=OneHotEncoder(); rows=e.fit_transform([{"city":"A","plan":"free"},{"city":"B","plan":"pro"}])
        self.assertEqual(len(rows[0]),4); self.assertEqual(sum(rows[0]),2)
        self.assertIn("city=A",e.feature_names_)
    def test_unknown_ignore_and_error(self):
        e=OneHotEncoder().fit([{"city":"A"}])
        self.assertEqual(e.transform([{"city":"Z"}]),[[0]])
        with self.assertRaises(ValueError):
            OneHotEncoder("error").fit([{"city":"A"}]).transform([{"city":"Z"}])


if __name__=="__main__":
    unittest.main()
