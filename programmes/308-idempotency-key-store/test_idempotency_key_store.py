import unittest
import idempotency_key_store as m


class TestIdempotencyKeyStore(unittest.TestCase):
    def test_replay(self):
        store=m.IdempotencyStore()
        self.assertEqual(store.begin("k1",{"amount":10},now=0)[0],"proceed")
        self.assertEqual(store.begin("k1",{"amount":10},now=1)[0],"in_progress")
        store.complete("k1",{"id":"pay1"})
        status,response=store.begin("k1",{"amount":10},now=2)
        self.assertEqual((status,response),("replay",{"id":"pay1"}))
    def test_conflict_and_expiry(self):
        store=m.IdempotencyStore(ttl=100)
        store.begin("k1",{"amount":10},now=0)
        self.assertEqual(store.begin("k1",{"amount":99},now=1)[0],"conflict")
        self.assertEqual(store.begin("k1",{"amount":99},now=1000)[0],"proceed")


if __name__ == '__main__':
    unittest.main()
