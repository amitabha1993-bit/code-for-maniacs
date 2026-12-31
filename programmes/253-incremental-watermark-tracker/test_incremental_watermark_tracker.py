import unittest
from incremental_watermark_tracker import incremental
class T(unittest.TestCase):
    def test_incremental(self):
        r=incremental([{"id":1,"ts":10},{"id":2,"ts":20},{"id":2,"ts":20}],15)
        self.assertEqual(r["count"],1); self.assertEqual(r["new_watermark"],20)
    def test_no_new(self):
        r=incremental([{"id":1,"ts":5}],10); self.assertEqual(r["new_watermark"],10)
if __name__=="__main__": unittest.main()
