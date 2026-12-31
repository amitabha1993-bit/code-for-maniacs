import unittest
import password_hash_pbkdf2 as m


class TestPasswordHashPbkdf2(unittest.TestCase):
    def test_hash_verify(self):
        stored=m.hash_password("correct horse",iterations=1000,salt=b"0123456789abcdef")
        self.assertTrue(m.verify_password("correct horse",stored))
        self.assertFalse(m.verify_password("wrong",stored))
    def test_rehash(self):
        stored=m.hash_password("pw-example",iterations=1000,salt=b"0123456789abcdef")
        self.assertTrue(m.needs_rehash(stored)); self.assertFalse(m.needs_rehash(stored,min_iterations=1000))
        self.assertFalse(m.verify_password("x","garbage"))


if __name__ == '__main__':
    unittest.main()
