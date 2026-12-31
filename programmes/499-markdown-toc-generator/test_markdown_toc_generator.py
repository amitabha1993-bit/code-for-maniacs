"""Tests for Markdown TOC Generator."""
import unittest
from markdown_toc_generator import *  # noqa: F401,F403


class TestTOC(unittest.TestCase):
    MD="# Title\n\n## Getting Started\n\n```\n# not a heading\n```\n\n## Getting Started\n\n### Deep Dive!\n"
    def test_headings_skip_code(self):
        headings=extract_headings(self.MD)
        self.assertEqual(len(headings),4)
        self.assertNotIn("not a heading",[h["text"] for h in headings])
    def test_toc_anchors_and_duplicates(self):
        toc=generate_toc(self.MD)
        self.assertIn("- [Getting Started](#getting-started)",toc)
        self.assertIn("(#getting-started-1)",toc)
        self.assertIn("(#deep-dive)",toc)


if __name__=="__main__":
    unittest.main()
