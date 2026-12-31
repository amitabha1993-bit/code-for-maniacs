import unittest
import feature_flag_evaluator as m


class TestFeatureFlagEvaluator(unittest.TestCase):
    def test_allow_deny_kill(self):
        config={"new_ui":{"enabled":True,"rollout_percent":0,"allow":["ada"],"deny":["bob"]},
                "beta":{"enabled":True,"kill_switch":True,"allow":["ada"]}}
        self.assertTrue(m.is_enabled("new_ui","ada",config)); self.assertFalse(m.is_enabled("new_ui","bob",config))
        self.assertFalse(m.is_enabled("beta","ada",config)); self.assertFalse(m.is_enabled("missing","ada",config))
    def test_rollout_deterministic(self):
        config={"f":{"enabled":True,"rollout_percent":50}}
        results=[m.is_enabled("f",f"user{i}",config) for i in range(200)]
        self.assertEqual(results,[m.is_enabled("f",f"user{i}",config) for i in range(200)])
        self.assertTrue(60<sum(results)<140)


if __name__ == '__main__':
    unittest.main()
