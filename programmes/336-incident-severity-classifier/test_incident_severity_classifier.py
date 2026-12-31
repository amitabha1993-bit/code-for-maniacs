import unittest
import incident_severity_classifier as m


class TestIncidentSeverityClassifier(unittest.TestCase):
    def test_sev1(self):
        result=m.classify(users_affected=900,total_users=1000,core_service_down=True,duration_minutes=30)
        self.assertEqual(result["severity"],"SEV1"); self.assertTrue(result["page_oncall"])
    def test_low_severity(self):
        result=m.classify(users_affected=2,total_users=10000,degraded_only=True)
        self.assertEqual(result["severity"],"SEV4"); self.assertFalse(result["page_oncall"])
        self.assertEqual(m.classify(security=True,data_loss=True)["severity"],"SEV1")


if __name__ == '__main__':
    unittest.main()
