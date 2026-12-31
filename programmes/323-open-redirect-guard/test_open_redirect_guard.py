import unittest
import open_redirect_guard as m


class TestOpenRedirectGuard(unittest.TestCase):
    def test_relative_ok(self):
        self.assertEqual(m.safe_redirect("/dashboard?tab=1"),"/dashboard?tab=1")
        self.assertTrue(m.is_safe_redirect("/settings"))
    def test_external_blocked(self):
        self.assertEqual(m.safe_redirect("https://evil.example/phish"),"/")
        self.assertEqual(m.safe_redirect("//evil.example"),"/")
        self.assertEqual(m.safe_redirect("javascript:alert(1)"),"/")
        self.assertEqual(m.safe_redirect("https://app.example.com/home",allowed_hosts=["app.example.com"]),
                         "https://app.example.com/home")


if __name__ == '__main__':
    unittest.main()
