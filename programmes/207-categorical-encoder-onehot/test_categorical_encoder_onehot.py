import unittest
from categorical_encoder_onehot import one_hot
class T(unittest.TestCase):
    def test_encode(self):
        r=one_hot(["red","blue"]); self.assertEqual(r["encoded"][0],{"blue":0,"red":1})
    def test_unknown(self):
        with self.assertRaises(ValueError): one_hot(["green"],["red"],"error")
if __name__=="__main__": unittest.main()
