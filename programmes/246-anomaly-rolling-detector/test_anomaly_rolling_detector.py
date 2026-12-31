import unittest
from anomaly_rolling_detector import detect
class T(unittest.TestCase):
    def test_anomaly(self):
        r=detect([10,11,10,11,10,50],5,2.0); self.assertEqual(r[0]["index"],5)
    def test_calm(self): self.assertEqual(detect([10,11,10,11],3,3.0),[])
if __name__=="__main__": unittest.main()
