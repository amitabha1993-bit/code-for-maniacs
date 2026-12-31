import unittest
import readiness_liveness_probe as m


class TestReadinessLivenessProbe(unittest.TestCase):
    def test_liveness(self):
        self.assertTrue(m.liveness(0,now=30,started_at=0)["alive"])  # startup grace
        self.assertFalse(m.liveness(0,now=1000,started_at=0)["alive"])
        self.assertTrue(m.liveness(990,now=1000,started_at=0)["alive"])
    def test_readiness(self):
        result=m.readiness({"db":True,"cache":False,"queue":False},required=["db","queue"])
        self.assertFalse(result["ready"]); self.assertEqual(result["missing_required"],["queue"])
        self.assertEqual(result["optional_down"],["cache"])


if __name__ == '__main__':
    unittest.main()
