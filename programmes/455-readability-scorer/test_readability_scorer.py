"""Tests for Readability Scorer."""
import unittest
from readability_scorer import *  # noqa: F401,F403


class TestReadability(unittest.TestCase):
    def test_easy_text_scores_high(self):
        easy="The cat sat. The dog ran. We had fun."
        hard=("The institutionalisation of interdisciplinary methodologies "
              "necessitates comprehensive organisational restructuring initiatives.")
        self.assertGreater(flesch_reading_ease(easy),flesch_reading_ease(hard))
    def test_report_fields(self):
        r=readability_report("Hello world. This is a test.")
        self.assertEqual(r["sentences"],2); self.assertIn("fk_grade",r); self.assertIn("level",r)


if __name__=="__main__":
    unittest.main()
