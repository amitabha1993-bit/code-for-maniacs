import unittest
from xml_wellformedness_checker import check
class T(unittest.TestCase):
    def test_valid(self): self.assertEqual(check("<r><a/></r>")["elements"],2)
    def test_invalid(self): self.assertFalse(check("<r>")["valid"])
if __name__=="__main__": unittest.main()
