import unittest
from boolean_field_normaliser import to_bool, normalise_rows
class T(unittest.TestCase):
    def test_bool(self):
        self.assertTrue(to_bool("YES")); self.assertFalse(to_bool(0))
    def test_rows(self): self.assertEqual(normalise_rows([{"a":"x"}],"a")["error_rows"],[0])
if __name__=="__main__": unittest.main()
