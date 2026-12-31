import unittest
from csv_dialect_sniffer import sniff
class T(unittest.TestCase):
    def test_semicolon(self): self.assertEqual(sniff("a;b\n1;2\n3;4")["delimiter"],";")
    def test_comma_and_empty(self):
        self.assertEqual(sniff("a,b\n1,2")["columns"],2)
        with self.assertRaises(ValueError): sniff("  ")
if __name__=="__main__": unittest.main()
