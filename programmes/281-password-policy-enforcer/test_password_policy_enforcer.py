import unittest
import password_policy_enforcer as m


class TestPasswordPolicyEnforcer(unittest.TestCase):
    def test_good(self):
        self.assertTrue(m.is_acceptable("Tr7!mango-Kite42",username="ada"))
    def test_bad(self):
        errors=m.check_password("AdaPassword1111",username="ada",history=("AdaPassword1111",))
        self.assertGreaterEqual(len(errors),3)
        self.assertFalse(m.is_acceptable("short"))


if __name__ == '__main__':
    unittest.main()
