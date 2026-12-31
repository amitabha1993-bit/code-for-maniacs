import unittest
import cache_stampede_singleflight as m


class TestCacheStampedeSingleflight(unittest.TestCase):
    def test_compute_once(self):
        flight=m.SingleFlight(); calls=[]
        def compute(): calls.append(1); return 42
        self.assertEqual(flight.get_or_compute("k",compute),42)
        self.assertEqual(flight.get_or_compute("k",compute),42)
        self.assertEqual(len(calls),1)
    def test_leader_waiter_and_failure(self):
        flight=m.SingleFlight()
        self.assertEqual(flight.begin("k")[0],"leader"); self.assertEqual(flight.begin("k")[0],"wait")
        flight.fail("k"); self.assertEqual(flight.begin("k")[0],"leader")
        flight.complete("k","v"); self.assertEqual(flight.begin("k"),("cached","v"))


if __name__ == '__main__':
    unittest.main()
