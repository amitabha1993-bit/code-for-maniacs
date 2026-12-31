import unittest
from text_field_trimmer_case import clean_text, clean_rows
class T(unittest.TestCase):
    def test_clean(self): self.assertEqual(clean_text("  Hello   World ","lower"),"hello world")
    def test_rows(self): self.assertEqual(clean_rows([{"c":" DELHI "}],["c"])[0]["c"],"delhi")
if __name__=="__main__": unittest.main()
