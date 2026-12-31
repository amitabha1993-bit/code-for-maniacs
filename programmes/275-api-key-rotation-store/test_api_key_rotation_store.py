import unittest
import api_key_rotation_store as m


class TestApiKeyRotationStore(unittest.TestCase):
    def test_create_verify_revoke(self):
        store=m.ApiKeyStore(); key=store.create("team-a",now=100)
        self.assertEqual(store.verify(key,101),"team-a"); self.assertIsNone(store.verify(key+"x",101))
        store.revoke(key); self.assertIsNone(store.verify(key,101))
    def test_rotation_grace(self):
        store=m.ApiKeyStore(); old=store.create("team-b",now=0)
        new=store.rotate(old,now=100,grace_seconds=50)
        self.assertEqual(store.verify(old,120),"team-b"); self.assertIsNone(store.verify(old,200))
        self.assertEqual(store.verify(new,10**9),"team-b")


if __name__ == '__main__':
    unittest.main()
