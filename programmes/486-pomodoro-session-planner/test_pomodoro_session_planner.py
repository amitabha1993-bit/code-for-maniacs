"""Tests for Pomodoro Session Planner."""
import unittest
from pomodoro_session_planner import *  # noqa: F401,F403


class TestPomodoro(unittest.TestCase):
    def test_plan_structure(self):
        plan=plan_pomodoros([{"name":"A","pomodoros":4},{"name":"B","pomodoros":1}])
        types=[s["type"] for s in plan["schedule"]]
        self.assertIn("long_break",types); self.assertEqual(plan["total_work_minutes"],125)
        self.assertEqual(types[-1],"work")
    def test_timer_transitions(self):
        t=PomodoroTimer(work=10,short_break=3,long_break=8,cycles=2)
        t.start(); t.tick(10); self.assertEqual(t.phase,"break"); self.assertEqual(t.completed,1)
        t.tick(3); self.assertEqual(t.phase,"work")
        t.pause(); t.tick(100); self.assertEqual(t.phase,"work")


if __name__=="__main__":
    unittest.main()
