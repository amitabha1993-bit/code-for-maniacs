"""Tests for Todo Priority Scorer."""
import unittest
from todo_priority_scorer import *  # noqa: F401,F403


from datetime import date
class TestTodo(unittest.TestCase):
    def test_overdue_important_first(self):
        tasks=[{"name":"easy later","importance":1,"due":date(2027,2,1)},
               {"name":"urgent","importance":5,"due":date(2026,12,30)}]
        ranked=rank_tasks(tasks,today=date(2027,1,1))
        self.assertEqual(ranked[0]["name"],"urgent"); self.assertEqual(ranked[0]["quadrant"],"do")
    def test_quadrants(self):
        r=score_task({"name":"plan","importance":5,"due":date(2027,3,1)},today=date(2027,1,1))
        self.assertEqual(r["quadrant"],"schedule")


if __name__=="__main__":
    unittest.main()
