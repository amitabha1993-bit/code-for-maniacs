import unittest
import priority_job_queue as m


class TestPriorityJobQueue(unittest.TestCase):
    def test_priority_order(self):
        queue=m.PriorityJobQueue(aging_per_second=0)
        queue.push("low",10,0); queue.push("high",1,0); queue.push("mid",5,0)
        self.assertEqual([queue.pop(0) for _ in range(3)],["high","mid","low"])
    def test_aging(self):
        queue=m.PriorityJobQueue(aging_per_second=1)
        queue.push("old-low",10,0); queue.push("new-high",5,100)
        self.assertEqual(queue.peek(100),"old-low"); self.assertEqual(len(queue),2)


if __name__ == '__main__':
    unittest.main()
