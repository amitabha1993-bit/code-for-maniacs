"""Tests for Programme 001. Run: python3 -m unittest -v"""
import tempfile
import unittest
from pathlib import Path

from csv_etl_cleaner import clean_csv, clean_header


class CleanHeaderTest(unittest.TestCase):
    def test_header_normalised(self):
        self.assertEqual(clean_header(" Full Name "), "full_name")


class CleanCsvTest(unittest.TestCase):
    def run_clean(self, text, required=()):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        src = Path(tmp.name) / "in.csv"
        dst = Path(tmp.name) / "out.csv"
        src.write_text(text, encoding="utf-8")
        report = clean_csv(src, dst, list(required))
        return report, dst.read_text(encoding="utf-8"), src.read_text(encoding="utf-8")

    def test_trims_dedupes_and_rejects_empty(self):
        report, out, _ = self.run_clean(
            "Name, Email \n Amit , a@x.com \nAmit,a@x.com\n,\nRiya,r@x.com\n",
            required=["name", "email"],
        )
        self.assertEqual(report["rows_in"], 4)
        self.assertEqual(report["rows_out"], 2)
        self.assertEqual(report["duplicates_removed"], 1)
        self.assertEqual(report["rows_rejected"], 1)
        self.assertIn("name,email", out)
        self.assertIn("Amit,a@x.com", out)

    def test_input_file_never_changed(self):
        original = "Name\n Amit \n"
        _, _, after = self.run_clean(original)
        self.assertEqual(after, original)

    def test_same_input_output_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.csv"
            path.write_text("Name\nAmit\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                clean_csv(path, path, [])

    def test_missing_required_column_rejected(self):
        with self.assertRaises(ValueError):
            self.run_clean("Name\nAmit\n", required=["email"])


if __name__ == "__main__":
    unittest.main()
