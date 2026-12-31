import unittest
from xml_to_dict_parser import xml_to_dict
class T(unittest.TestCase):
    def test_parse(self):
        r=xml_to_dict('<r><i id="1">a</i><i id="2">b</i></r>')
        self.assertEqual(r["r"]["i"][1]["#text"],"b")
    def test_bad(self):
        with self.assertRaises(ValueError): xml_to_dict("<r>")
if __name__=="__main__": unittest.main()
