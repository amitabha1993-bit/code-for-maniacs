import unittest
import route_conflict_detector as m


class TestRouteConflictDetector(unittest.TestCase):
    def test_shadowed(self):
        conflicts=m.find_conflicts([("GET","/users/{id}"),("GET","/users/{name}"),("POST","/users/{id}")])
        self.assertEqual(len(conflicts),1); self.assertEqual(conflicts[0]["type"],"shadowed")
    def test_clean_and_param(self):
        self.assertTrue(m.is_clean([("GET","/a"),("GET","/b/{id}")]))
        self.assertEqual(m.find_conflicts([("GET","/{id}/{id}")])[0]["type"],"duplicate_param")


if __name__ == '__main__':
    unittest.main()
