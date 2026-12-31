import unittest
import delayed_retry_job_queue as m


class TestDelayedRetryJobQueue(unittest.TestCase):
    def test_backoff_schedule(self):
        queue=m.DelayedQueue(base_delay=10)
        self.assertEqual(queue.schedule("job",now=0,attempt=1),10)
        self.assertEqual(queue.schedule("job2",now=0,attempt=3),40)
        self.assertEqual(queue.pop_due(10),[("job",1)])
    def test_dead_after_max(self):
        queue=m.DelayedQueue(max_attempts=3)
        self.assertIsNone(queue.schedule("hopeless",now=0,attempt=3))
        self.assertEqual(queue.dead,["hopeless"])


if __name__ == '__main__':
    unittest.main()
