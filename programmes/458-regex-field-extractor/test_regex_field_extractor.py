"""Tests for Regex Field Extractor."""
import unittest
from regex_field_extractor import *  # noqa: F401,F403


class TestFieldEx(unittest.TestCase):
    def test_typed_extraction(self):
        ex=(FieldExtractor().add("total",r"total[:\s]*([\d,]+\.?\d*)",float,required=True)
            .add("qty",r"qty[:\s]*(\d+)",int,default=1))
        out=ex.extract("Qty: 4 Total: 1,250.50")
        self.assertEqual(out["total"],1250.50); self.assertEqual(out["qty"],4)
        self.assertEqual(out["_missing_required"],[])
    def test_missing_required_and_default(self):
        ex=FieldExtractor().add("total",r"total[:\s]*(\d+)",float,required=True).add("qty",r"qty[:\s]*(\d+)",int,default=1)
        out=ex.extract("no numbers here")
        self.assertEqual(out["_missing_required"],["total"]); self.assertEqual(out["qty"],1)


if __name__=="__main__":
    unittest.main()
