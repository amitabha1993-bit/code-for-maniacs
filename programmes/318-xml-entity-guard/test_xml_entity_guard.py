import unittest
import xml_entity_guard as m


class TestXmlEntityGuard(unittest.TestCase):
    def test_safe_xml(self):
        result=m.inspect_xml("<root><name>Ada &amp; Co</name></root>")
        self.assertTrue(result["safe"])
    def test_xxe_detected(self):
        xml='<?xml version="1.0"?><!DOCTYPE r [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><r>&xxe;</r>'
        result=m.inspect_xml(xml)
        self.assertFalse(result["safe"]); self.assertTrue(any("external entity" in f for f in result["findings"]))


if __name__ == '__main__':
    unittest.main()
