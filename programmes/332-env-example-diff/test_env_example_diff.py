import unittest
import env_example_diff as m


class TestEnvExampleDiff(unittest.TestCase):
    def test_diff(self):
        result=m.diff_env("A=1\nB=\nEXTRA=9\n","A=\nB=\nC=\n")
        self.assertEqual(result["missing"],["C"]); self.assertEqual(result["empty"],["B"])
        self.assertEqual(result["extra_undocumented"],["EXTRA"]); self.assertEqual(result["ok"],["A"])
    def test_complete(self):
        self.assertTrue(m.is_complete("A=1\nB=2","A=\nB="))
        self.assertFalse(m.is_complete("A=1","A=\nB="))


if __name__ == '__main__':
    unittest.main()
