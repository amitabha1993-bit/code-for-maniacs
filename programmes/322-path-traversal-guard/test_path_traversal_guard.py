import unittest
import path_traversal_guard as m


class TestPathTraversalGuard(unittest.TestCase):
    def test_inside_ok(self):
        path=m.safe_join("/srv/files","docs/report.pdf",allowed_extensions={".pdf"})
        self.assertEqual(path,"/srv/files/docs/report.pdf")
    def test_escapes_rejected(self):
        for bad in ("../secret.txt","../../etc/passwd","/etc/passwd","docs/../../secret"):
            self.assertFalse(m.is_safe("/srv/files",bad),bad)
        self.assertFalse(m.is_safe("/srv/files","run.exe",allowed_extensions={".pdf"}))


if __name__ == '__main__':
    unittest.main()
