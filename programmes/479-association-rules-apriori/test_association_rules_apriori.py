"""Tests for Association Rules Apriori."""
import unittest
from association_rules_apriori import *  # noqa: F401,F403


class TestApriori(unittest.TestCase):
    TX=[["milk","bread"],["milk","bread","butter"],["bread","butter"],["milk","bread"],["milk","butter"]]
    def test_frequent(self):
        freq=frequent_itemsets(self.TX,0.4)
        self.assertIn(frozenset(["milk","bread"]),freq)
        self.assertAlmostEqual(freq[frozenset(["bread"])],0.8)
    def test_rules_confidence_lift(self):
        rules=association_rules(self.TX,0.4,0.6)
        self.assertTrue(rules)
        self.assertTrue(all(r["confidence"]>=0.6 for r in rules))
        self.assertTrue(all("lift" in r for r in rules))


if __name__=="__main__":
    unittest.main()
