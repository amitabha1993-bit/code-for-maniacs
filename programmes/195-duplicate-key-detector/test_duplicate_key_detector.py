import unittest
from duplicate_key_detector import duplicates
class T(unittest.TestCase):
    def test_dup(self): self.assertEqual(duplicates([{"id":1},{"id":1},{"id":2}],"id")["extra_rows"],1)
    def test_none(self): self.assertEqual(duplicates([{"id":1}],"id")["duplicate_keys"],0)
if __name__=="__main__": unittest.main()
