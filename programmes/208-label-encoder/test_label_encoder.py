import unittest
from label_encoder import LabelEncoder
class T(unittest.TestCase):
    def test_encode(self):
        e=LabelEncoder(); self.assertEqual(e.fit_transform(["b","a","b"]),[1,0,1])
        self.assertEqual(e.inverse([0,1]),["a","b"])
    def test_unknown(self):
        e=LabelEncoder().fit(["a"]); self.assertEqual(e.transform(["z"]),[-1])
if __name__=="__main__": unittest.main()
