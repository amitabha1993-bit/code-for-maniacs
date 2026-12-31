import unittest
import ip_allowlist_cidr as m


class TestIpAllowlistCidr(unittest.TestCase):
    def test_longest_prefix_wins(self):
        policy=m.IpPolicy().add("10.0.0.0/8",True).add("10.1.2.0/24",False)
        self.assertTrue(policy.is_allowed("10.9.9.9")); self.assertFalse(policy.is_allowed("10.1.2.3"))
        self.assertFalse(policy.is_allowed("192.168.1.1"))
    def test_ipv6_and_default(self):
        policy=m.IpPolicy(default_allow=True).add("2001:db8::/32",False)
        self.assertFalse(policy.is_allowed("2001:db8::1")); self.assertTrue(policy.is_allowed("8.8.8.8"))


if __name__ == '__main__':
    unittest.main()
