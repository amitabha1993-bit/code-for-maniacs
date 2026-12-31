import unittest
from timestamp_normaliser_utc import to_utc
class T(unittest.TestCase):
    def test_ist(self): self.assertEqual(to_utc("2026-12-31T17:30:00+05:30"),"2026-12-31T12:00:00Z")
    def test_naive(self):
        self.assertEqual(to_utc("2026-01-01T05:30:00",5.5),"2026-01-01T00:00:00Z")
        with self.assertRaises(ValueError): to_utc("2026-01-01T05:30:00")
if __name__=="__main__": unittest.main()
