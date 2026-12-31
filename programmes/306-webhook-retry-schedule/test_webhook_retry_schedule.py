import unittest
import webhook_retry_schedule as m


class TestWebhookRetrySchedule(unittest.TestCase):
    def test_schedule_grows_and_caps(self):
        delays=m.retry_delays(max_attempts=8,base_seconds=60,max_seconds=3600,jitter=0)
        self.assertEqual(delays[:3],[60,120,240]); self.assertEqual(delays[-1],3600)
    def test_times_and_status(self):
        times=m.attempt_times(0,max_attempts=2,base_seconds=10,jitter=0)
        self.assertEqual(times,[0,10,30])
        self.assertTrue(m.should_retry_status(503)); self.assertFalse(m.should_retry_status(404))


if __name__ == '__main__':
    unittest.main()
