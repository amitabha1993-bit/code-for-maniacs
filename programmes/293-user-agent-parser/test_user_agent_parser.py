import unittest
import user_agent_parser as m


class TestUserAgentParser(unittest.TestCase):
    def test_chrome_windows(self):
        ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        result=m.parse_user_agent(ua)
        self.assertEqual((result["browser"],result["os"],result["device"]),("Chrome","Windows","desktop"))
    def test_mobile_and_bot(self):
        ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0) AppleWebKit Safari/604.1 Mobile"
        self.assertEqual(m.parse_user_agent(ua)["device"],"mobile")
        self.assertTrue(m.parse_user_agent("curl/8.0")["is_bot"])


if __name__ == '__main__':
    unittest.main()
