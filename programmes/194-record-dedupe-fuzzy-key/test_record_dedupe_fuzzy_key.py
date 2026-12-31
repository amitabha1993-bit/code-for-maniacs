import unittest
from record_dedupe_fuzzy_key import dedupe_fuzzy
class T(unittest.TestCase):
    def test_fuzzy(self): self.assertEqual(dedupe_fuzzy([{"n":"Acme Ltd."},{"n":"acme ltd"}],["n"])["removed"],1)
    def test_distinct(self): self.assertEqual(dedupe_fuzzy([{"n":"A"},{"n":"B"}],["n"])["removed"],0)
if __name__=="__main__": unittest.main()
