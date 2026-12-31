import unittest
from json_flattener import flatten
class T(unittest.TestCase):
    def test_flat(self): self.assertEqual(flatten({"a":{"b":1},"c":[10]}),{"a.b":1,"c.0":10})
    def test_bad(self):
        with self.assertRaises(TypeError): flatten(5)
if __name__=="__main__": unittest.main()
