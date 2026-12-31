import unittest
import request_validation_engine as m


class TestRequestValidationEngine(unittest.TestCase):
    def test_valid(self):
        schema={"name":{"type":str,"min_length":2,"strip":True},"age":{"type":int,"min":0,"max":120},"role":{"type":str,"required":False,"default":"user"}}
        cleaned,errors=m.validate({"name":"  Ada ","age":36},schema)
        self.assertEqual(errors,{}); self.assertEqual(cleaned,{"name":"Ada","age":36,"role":"user"})
    def test_collects_errors(self):
        cleaned,errors=m.validate({"age":True,"extra":1},{"name":{"type":str},"age":{"type":int}})
        self.assertEqual(set(errors),{"name","age","extra"})


if __name__ == '__main__':
    unittest.main()
