import unittest
from minmax_scaler import minmax_scale, minmax_inverse
class T(unittest.TestCase):
    def test_scale(self): self.assertEqual(minmax_scale([10,20,30]),[0.0,0.5,1.0])
    def test_inverse(self): self.assertEqual(minmax_inverse([0.5],10,30),[20.0])
if __name__=="__main__": unittest.main()
