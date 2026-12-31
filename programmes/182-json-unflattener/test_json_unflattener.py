import unittest
from json_unflattener import unflatten
class T(unittest.TestCase):
    def test_unflat(self): self.assertEqual(unflatten({"a.b":1,"a.c":2}),{"a":{"b":1,"c":2}})
    def test_conflict(self):
        with self.assertRaises(ValueError): unflatten({"a":1,"a.b":2})
if __name__=="__main__": unittest.main()
