import unittest
import optimistic_locking_version as m


class TestOptimisticLockingVersion(unittest.TestCase):
    def test_update_flow(self):
        record=m.Record({"name":"Ada","city":"Kolkata"})
        data,version=record.snapshot()
        self.assertEqual(record.update(version,{"city":"Delhi"}),2)
        self.assertEqual(record.data["city"],"Delhi")
    def test_conflict(self):
        record=m.Record({"name":"Ada"}); record.update(1,{"name":"Grace"})
        with self.assertRaises(m.VersionConflict) as ctx:
            record.update(1,{"name":"Hedy"})
        self.assertEqual(ctx.exception.current_version,2)
        self.assertEqual(m.if_match_version('"v3"'),3)


if __name__ == '__main__':
    unittest.main()
