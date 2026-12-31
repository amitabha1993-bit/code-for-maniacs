import unittest
import api_version_negotiator as m


class TestApiVersionNegotiator(unittest.TestCase):
    def test_sources(self):
        self.assertEqual(m.negotiate([1,2,3],path="/v2/users")["version"],2)
        self.assertEqual(m.negotiate([1,2],accept="application/vnd.shop.v2+json")["source"],"accept")
    def test_downgrade_and_error(self):
        self.assertTrue(m.negotiate([1,2],header="5")["downgraded"])
        with self.assertRaises(ValueError): m.negotiate([2,3],path="/v1/x")


if __name__ == '__main__':
    unittest.main()
