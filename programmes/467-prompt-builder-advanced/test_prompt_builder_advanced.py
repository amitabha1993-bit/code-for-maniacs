"""Tests for Prompt Builder Advanced."""
import unittest
from prompt_builder_advanced import *  # noqa: F401,F403


class TestPromptBuilder(unittest.TestCase):
    def test_build_with_default_and_conditional(self):
        p=(PromptBuilder().section("Role","You are a {role}.")
           .section("Extra","secret",when=False)
           .section("Task","Explain {topic}.")
           .variable("role",default="teacher").variable("topic","gravity",required=True))
        out=p.build(); self.assertIn("teacher",out); self.assertIn("gravity",out)
        self.assertNotIn("secret",out)
    def test_missing_required_raises(self):
        p=PromptBuilder().section("Task","Do {thing}").variable("thing",required=True)
        self.assertEqual(p.missing(),["thing"])
        with self.assertRaises(ValueError): p.build()


if __name__=="__main__":
    unittest.main()
