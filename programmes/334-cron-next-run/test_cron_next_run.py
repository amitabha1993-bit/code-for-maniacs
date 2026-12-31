import unittest
import cron_next_run as m


class TestCronNextRun(unittest.TestCase):
    def test_daily(self):
        from datetime import datetime
        self.assertEqual(m.next_run("30 9 * * *",datetime(2026,1,1,9,0)),datetime(2026,1,1,9,30))
        self.assertEqual(m.next_run("30 9 * * *",datetime(2026,1,1,9,30)),datetime(2026,1,2,9,30))
    def test_steps_and_weekday(self):
        from datetime import datetime
        # every 15 minutes
        self.assertEqual(m.next_run("*/15 * * * *",datetime(2026,1,1,10,7)),datetime(2026,1,1,10,15))
        # Mondays 08:00; 2026-01-01 is a Thursday, next Monday is 2026-01-05
        self.assertEqual(m.next_run("0 8 * * 1",datetime(2026,1,1,0,0)),datetime(2026,1,5,8,0))
        with self.assertRaises(ValueError): m.parse_cron("* * *")


if __name__ == '__main__':
    unittest.main()
