import unittest
from record_dedupe_exact import dedupe
class T(unittest.TestCase):
    def test_key(self): self.assertEqual(dedupe([{"id":1,"v":"a"},{"id":1,"v":"b"}],["id"])["removed"],1)
    def test_full(self): self.assertEqual(dedupe([{"a":1},{"a":1}])["kept"],1)
if __name__=="__main__": unittest.main()
