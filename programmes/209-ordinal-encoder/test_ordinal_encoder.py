import unittest
from ordinal_encoder import ordinal_encode, ordinal_decode
class T(unittest.TestCase):
    def test_encode(self): self.assertEqual(ordinal_encode(["low","high"],["low","medium","high"]),[0,2])
    def test_decode_unknown(self):
        self.assertEqual(ordinal_decode([1,-1],["a","b"]),["b",None])
        with self.assertRaises(ValueError): ordinal_encode([],[])
if __name__=="__main__": unittest.main()
