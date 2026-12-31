import unittest
from delimited_text_splitter import split_line
class T(unittest.TestCase):
    def test_quoted(self): self.assertEqual(split_line('a,"b,c",d'),["a","b,c","d"])
    def test_semicolon(self): self.assertEqual(split_line("a; b",";"),["a","b"])
if __name__=="__main__": unittest.main()
