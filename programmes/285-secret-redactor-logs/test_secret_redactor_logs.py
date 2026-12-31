import unittest
import secret_redactor_logs as m


class TestSecretRedactorLogs(unittest.TestCase):
    def test_dict(self):
        out=m.redact({"user":"ada","password":"hunter2-example","nested":{"api_key":"sk_demo_123","ok":1}})
        self.assertEqual(out["password"],"***"); self.assertEqual(out["nested"]["api_key"],"***"); self.assertEqual(out["user"],"ada")
    def test_text(self):
        out=m.redact_text("Authorization Bearer abcDEF123 token=xyz789 done")
        self.assertNotIn("abcDEF123",out); self.assertNotIn("xyz789",out); self.assertIn("done",out)


if __name__ == '__main__':
    unittest.main()
