import unittest
import cursor_pagination as m


class TestCursorPagination(unittest.TestCase):
    def test_pages(self):
        items=[{"id":i} for i in range(1,8)]
        first=m.paginate(items,limit=3); self.assertEqual([x["id"] for x in first["items"]],[1,2,3])
        second=m.paginate(items,limit=3,cursor=first["next_cursor"])
        self.assertEqual([x["id"] for x in second["items"]],[4,5,6])
    def test_last_and_invalid(self):
        items=[{"id":1},{"id":2}]
        page=m.paginate(items,limit=5); self.assertFalse(page["has_more"]); self.assertIsNone(page["next_cursor"])
        with self.assertRaises(ValueError): m.decode_cursor("!!!not-base64-json!!!")


if __name__ == '__main__':
    unittest.main()
