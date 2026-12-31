import unittest
import csrf_token_manager as m


class TestCsrfTokenManager(unittest.TestCase):
    def test_issue_validate_rotate(self):
        csrf=m.CsrfManager("demo-secret"); token=csrf.issue("sess1")
        self.assertTrue(csrf.validate("sess1",token)); self.assertFalse(csrf.validate("other",token))
        csrf.rotate("sess1"); self.assertFalse(csrf.validate("sess1",token))
    def test_double_submit(self):
        self.assertTrue(m.double_submit_ok("abc","abc")); self.assertFalse(m.double_submit_ok("abc","abd"))
        self.assertFalse(m.double_submit_ok("",""))


if __name__ == '__main__':
    unittest.main()
