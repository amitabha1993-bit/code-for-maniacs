import unittest
import refresh_token_rotation as m


class TestRefreshTokenRotation(unittest.TestCase):
    def test_rotation(self):
        store=m.RefreshStore(); family,token=store.issue("u1")
        token2=store.rotate(family,token); self.assertNotEqual(token,token2)
        self.assertTrue(store.rotate(family,token2))
    def test_reuse_revokes(self):
        store=m.RefreshStore(); family,token=store.issue("u2")
        token2=store.rotate(family,token)
        with self.assertRaises(ValueError): store.rotate(family,token)
        with self.assertRaises(ValueError): store.rotate(family,token2)


if __name__ == '__main__':
    unittest.main()
