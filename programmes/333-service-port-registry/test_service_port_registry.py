import unittest
import service_port_registry as m


class TestServicePortRegistry(unittest.TestCase):
    def test_conflicts(self):
        services=[{"name":"api","port":8000},{"name":"worker","port":8000},
                  {"name":"api-staging","port":8000,"env":"staging"}]
        conflicts=m.find_conflicts(services)
        self.assertEqual(len(conflicts),1); self.assertEqual(conflicts[0]["services"],["api","worker"])
    def test_suggest_and_privileged(self):
        self.assertEqual(m.suggest_port([{"name":"api","port":8000},{"name":"x","port":8001}]),8002)
        warnings=m.find_conflicts([{"name":"web","port":80}])
        self.assertEqual(warnings[0]["warning"],"privileged port")


if __name__ == '__main__':
    unittest.main()
