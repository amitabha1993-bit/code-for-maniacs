import unittest
from abc_pareto_analysis import abc
class T(unittest.TestCase):
    def test_abc(self):
        r=abc([("pen",80),("book",15),("bag",5)])
        self.assertEqual([x["class"] for x in r],["A","B","C"])
    def test_empty(self):
        with self.assertRaises(ValueError): abc([])
if __name__=="__main__": unittest.main()
