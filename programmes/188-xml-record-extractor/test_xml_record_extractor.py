import unittest
from xml_record_extractor import extract_records
class T(unittest.TestCase):
    def test_extract(self):
        r=extract_records("<d><row id='1'><n>pen</n></row><row id='2'><n>book</n></row></d>","row")
        self.assertEqual(r[1],{"id":"2","n":"book"})
    def test_none(self): self.assertEqual(extract_records("<d/>","row"),[])
if __name__=="__main__": unittest.main()
