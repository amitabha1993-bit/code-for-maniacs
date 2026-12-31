import unittest
import dead_letter_queue as m


class TestDeadLetterQueue(unittest.TestCase):
    def test_add_stats_replay(self):
        dlq=m.DeadLetterQueue()
        dlq.add({"id":1},"timeout",3,now=100); dlq.add({"id":2},"timeout",9,now=100)
        self.assertEqual(dlq.stats()["by_reason"]["timeout"],2)
        self.assertEqual(len(dlq.replayable()),1); self.assertEqual(dlq.replay(1),{"id":1})
    def test_purge(self):
        dlq=m.DeadLetterQueue(); dlq.add({"id":1},"x",1,now=0); dlq.add({"id":2},"x",1,now=900)
        self.assertEqual(dlq.purge_older_than(now=1000,max_age=500),1)


if __name__ == '__main__':
    unittest.main()
