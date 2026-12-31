import unittest
from cumulative_sum_series import cumulative
class T(unittest.TestCase):
    def test_cumsum(self):
        r=cumulative([10,20,30]); self.assertEqual(r[-1]["cumsum"],60.0); self.assertEqual(r[-1]["cummean"],20.0)
    def test_empty(self): self.assertEqual(cumulative([]),[])
if __name__=="__main__": unittest.main()
