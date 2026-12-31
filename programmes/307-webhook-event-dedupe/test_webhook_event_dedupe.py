import unittest
import webhook_event_dedupe as m


class TestWebhookEventDedupe(unittest.TestCase):
    def test_new_duplicate_conflict(self):
        dedupe=m.EventDedupe()
        self.assertEqual(dedupe.check("evt1",{"a":1},now=0),"new")
        self.assertEqual(dedupe.check("evt1",{"a":1},now=10),"duplicate")
        self.assertEqual(dedupe.check("evt1",{"a":2},now=10),"conflict")
    def test_ttl_expiry(self):
        dedupe=m.EventDedupe(ttl=100)
        dedupe.check("evt1",{"a":1},now=0)
        self.assertEqual(dedupe.check("evt1",{"a":1},now=1000),"new")


if __name__ == '__main__':
    unittest.main()
