import unittest
import offset_pagination_meta as m


class TestOffsetPaginationMeta(unittest.TestCase):
    def test_slice_and_clamp(self):
        r=m.paginate(list(range(1,26)),page=99,per_page=10)
        self.assertEqual(r["page"],3); self.assertEqual(r["items"],[21,22,23,24,25]); self.assertFalse(r["has_next"])
    def test_empty_and_range(self):
        r=m.paginate([],page=1,per_page=500)
        self.assertEqual((r["total_pages"],r["per_page"]),(0,100)); self.assertEqual(m.page_range(5,10),[3,4,5,6,7])


if __name__ == '__main__':
    unittest.main()
