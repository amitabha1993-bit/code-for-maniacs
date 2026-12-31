import unittest
from join_key_validator import validate_join
class T(unittest.TestCase):
    def test_validate(self):
        r=validate_join([{"id":1},{"id":2},{"id":2}],[{"id":1}],"id")
        self.assertEqual(r["left_duplicate_keys"],1); self.assertEqual(r["match_rate"],0.5)
    def test_nulls(self): self.assertEqual(validate_join([{"id":None}],[],"id")["left_null_keys"],1)
if __name__=="__main__": unittest.main()
