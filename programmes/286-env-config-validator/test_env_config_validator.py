import unittest
import env_config_validator as m


class TestEnvConfigValidator(unittest.TestCase):
    def test_valid(self):
        schema={"PORT":{"type":int,"default":8000},"DEBUG":{"type":bool,"default":False},"APP_URL":{"type":str,"url":True}}
        config,errors=m.load_config({"APP_URL":"https://example.com","DEBUG":"yes"},schema)
        self.assertEqual(errors,{}); self.assertEqual(config,{"PORT":8000,"DEBUG":True,"APP_URL":"https://example.com"})
    def test_errors(self):
        config,errors=m.load_config({"PORT":"abc","MODE":"x"},{"PORT":{"type":int},"MODE":{"type":str,"choices":["dev","prod"]},"KEY":{"type":str}})
        self.assertEqual(set(errors),{"PORT","MODE","KEY"})


if __name__ == '__main__':
    unittest.main()
