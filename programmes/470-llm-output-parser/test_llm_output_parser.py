"""Tests for LLM Output Parser."""
import unittest
from llm_output_parser import *  # noqa: F401,F403


class TestLLMParse(unittest.TestCase):
    def test_extract_json_fenced_and_bare(self):
        self.assertEqual(extract_json('Here: ```json {"a": 1, "b": [2]} ``` done'),{"a":1,"b":[2]})
        self.assertEqual(extract_json('result is {"x": true} ok'),{"x":True})
    def test_code_and_steps_and_answer(self):
        text="1. First step\n2. Second step\n```python\nprint(1)\n```\nFinal answer: 42"
        self.assertEqual(parse_numbered_steps(text),["First step","Second step"])
        self.assertEqual(extract_code_blocks(text)[0]["language"],"python")
        self.assertEqual(extract_final_answer(text),"42")
    def test_key_values(self):
        self.assertEqual(parse_key_values("Name: Amit\nCity = Kolkata"),{"name":"Amit","city":"Kolkata"})


if __name__=="__main__":
    unittest.main()
