"""Tests for 343 GST E-Invoice Payload Builder."""
import unittest

from gst_einvoice_payload_builder import build_einvoice
class T(unittest.TestCase):
    def test_intra(self):
        p = build_einvoice("19ABCDE1234F1Z5","19FGHIJ5678K1Z6","INV-1",[{"qty":2,"unit_price":500,"rate_pct":18}])
        self.assertEqual(p["Total"], 1180.0); self.assertEqual(p["Igst"], 0.0)
    def test_inter_and_bad_gstin(self):
        p = build_einvoice("19ABCDE1234F1Z5","27FGHIJ5678K1Z6","INV-2",[{"qty":1,"unit_price":1000,"rate_pct":18}])
        self.assertEqual(p["Igst"], 180.0)
        with self.assertRaises(ValueError): build_einvoice("BAD","27FGHIJ5678K1Z6","X",[{"qty":1,"unit_price":1,"rate_pct":5}])


if __name__ == "__main__":
    unittest.main()
