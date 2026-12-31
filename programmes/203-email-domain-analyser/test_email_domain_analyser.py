import unittest
from email_domain_analyser import analyse
class T(unittest.TestCase):
    def test_domains(self):
        r=analyse(["a@gmail.com","b@Gmail.com","bad"])
        self.assertEqual(r["domains"]["gmail.com"],2); self.assertEqual(r["invalid"],["bad"])
    def test_empty(self): self.assertIsNone(analyse([])["top_domain"])
if __name__=="__main__": unittest.main()
