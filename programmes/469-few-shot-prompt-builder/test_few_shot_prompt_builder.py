"""Tests for Few-Shot Prompt Builder."""
import unittest
from few_shot_prompt_builder import *  # noqa: F401,F403


class TestFewShot(unittest.TestCase):
    def test_build_format(self):
        p=FewShotPrompt("Classify.").add_example("great","positive")
        out=p.build("bad")
        self.assertIn("Classify.",out); self.assertTrue(out.rstrip().endswith("Output:"))
        self.assertIn("Input: great",out)
    def test_similar_selection(self):
        p=FewShotPrompt("x")
        p.add_example("cat animal pet","A").add_example("stock market money","B")
        chosen=p.select_examples("my pet cat",k=1)
        self.assertEqual(chosen[0][1],"A")


if __name__=="__main__":
    unittest.main()
