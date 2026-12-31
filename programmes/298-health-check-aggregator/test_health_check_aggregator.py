import unittest
import health_check_aggregator as m


class TestHealthCheckAggregator(unittest.TestCase):
    def test_ok_and_degraded(self):
        health=m.run_health_checks({"db":lambda:True,"cache":lambda:"degraded"})
        self.assertEqual(health["status"],"degraded"); self.assertEqual(m.http_status_for(health),200)
    def test_down_on_exception(self):
        def boom(): raise RuntimeError("db gone")
        health=m.run_health_checks({"db":boom})
        self.assertEqual(health["status"],"down"); self.assertEqual(m.http_status_for(health),503)
        self.assertIn("db gone",health["checks"]["db"]["detail"])


if __name__ == '__main__':
    unittest.main()
