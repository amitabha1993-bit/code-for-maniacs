"""Tests for Chat History Manager."""
import unittest
from chat_history_manager import *  # noqa: F401,F403


class TestChatHistory(unittest.TestCase):
    def test_add_and_last_user(self):
        h=ChatHistory(1000,system="sys"); h.add("user","hello").add("assistant","hi")
        self.assertEqual(h.last_user_message(),"hello"); self.assertEqual(len(h.to_messages()),3)
    def test_trim_keeps_system_and_recent(self):
        h=ChatHistory(60,system="system prompt here")
        for i in range(10):
            h.add("user",f"message number {i} with some extra words")
            h.add("assistant",f"reply number {i} with some extra words")
        msgs=h.to_messages()
        self.assertEqual(msgs[0]["role"],"system")
        self.assertIn("9",msgs[-1]["content"])
        self.assertLessEqual(h.token_count(),60+40)


if __name__=="__main__":
    unittest.main()
