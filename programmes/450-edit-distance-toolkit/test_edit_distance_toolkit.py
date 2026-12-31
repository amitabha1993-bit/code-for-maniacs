"""Tests for Edit Distance Toolkit."""
import unittest
from edit_distance_toolkit import *  # noqa: F401,F403


class TestEdit(unittest.TestCase):
    def test_distances(self):
        self.assertEqual(levenshtein("kitten","sitting"),3)
        self.assertEqual(damerau_levenshtein("ca","ac"),1)
        self.assertEqual(hamming("1010","1001"),2)
    def test_operations_rebuild(self):
        ops=edit_operations("cat","cuts")
        self.assertEqual("".join(o[2] for o in ops),"cuts")
        self.assertEqual(sum(1 for o in ops if o[0]!="keep"),levenshtein("cat","cuts"))


if __name__=="__main__":
    unittest.main()
