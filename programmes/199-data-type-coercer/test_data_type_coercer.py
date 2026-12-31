import unittest
from data_type_coercer import coerce
class T(unittest.TestCase):
    def test_coerce(self): self.assertEqual(coerce([{"id":"7"}],{"id":"int"})["records"][0]["id"],7)
    def test_error(self): self.assertEqual(len(coerce([{"id":"x"}],{"id":"int"})["errors"]),1)
if __name__=="__main__": unittest.main()
