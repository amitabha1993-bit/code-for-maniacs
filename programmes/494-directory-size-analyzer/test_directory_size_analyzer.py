"""Tests for Directory Size Analyzer."""
import unittest
from directory_size_analyzer import *  # noqa: F401,F403


import os, tempfile
class TestDirSize(unittest.TestCase):
    def test_analyze_entries(self):
        out=analyze_entries([{"path":"a/x.jpg","size":3000},{"path":"b/y.pdf","size":1000},
                             {"path":"a/z.jpg","size":2000}])
        self.assertEqual(out["total_bytes"],6000)
        self.assertEqual(out["largest"][0]["path"],"a/x.jpg")
        self.assertEqual(out["by_extension"][".jpg"],5000)
        self.assertEqual(out["by_directory"]["a"],5000)
    def test_scan_real_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp,"f.txt"),"w") as fh: fh.write("hello")
            out=scan_directory(tmp)
            self.assertEqual(out["file_count"],1); self.assertEqual(out["total_bytes"],5)


if __name__=="__main__":
    unittest.main()
