"""Tests for Named Entity Extractor."""
import unittest
from named_entity_extractor import *  # noqa: F401,F403


class TestNER(unittest.TestCase):
    def test_extracts_types(self):
        e=extract_entities("Mail Amitabha Chakraborty at a@b.com, pay ₹1,500 by 31/12/2026, call 9876543210 #work @mithu")
        self.assertEqual(e["email"],["a@b.com"]); self.assertIn("₹1,500",e["money"])
        self.assertEqual(e["date"],["31/12/2026"]); self.assertEqual(e["hashtag"],["work"])
        self.assertIn("Amitabha Chakraborty",e["person_or_org"])
    def test_empty_text(self):
        e=extract_entities("nothing here"); self.assertEqual(e["email"],[])


if __name__=="__main__":
    unittest.main()
