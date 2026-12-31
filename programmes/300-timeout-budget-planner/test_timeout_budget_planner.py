import unittest
import timeout_budget_planner as m


class TestTimeoutBudgetPlanner(unittest.TestCase):
    def test_allocate(self):
        budget=m.allocate_budget(1000,{"db":3,"api":1})
        self.assertEqual(budget,{"db":750.0,"api":250.0})
        budget=m.allocate_budget(1000,{"db":{"weight":1,"min_ms":600},"api":1})
        self.assertEqual(budget["db"],800.0)
    def test_deadline(self):
        deadline=m.Deadline(start=100,total_ms=5000)
        self.assertEqual(deadline.remaining_ms(102),3000); self.assertFalse(deadline.expired(104))
        self.assertTrue(deadline.expired(106)); self.assertEqual(deadline.stage_timeout_ms(104,9999),1000)


if __name__ == '__main__':
    unittest.main()
