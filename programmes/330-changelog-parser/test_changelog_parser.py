import unittest
import changelog_parser as m


class TestChangelogParser(unittest.TestCase):
    SAMPLE="# Changelog\n\n## [Unreleased]\n### Added\n- Draft thing\n\n## [1.2.0] - 2026-01-01\n### Added\n- Export\n### Fixed\n- Crash on save\n"
    def test_parse(self):
        releases=m.parse_changelog(self.SAMPLE)
        self.assertEqual([r["version"] for r in releases],["Unreleased","1.2.0"])
        self.assertEqual(releases[1]["sections"]["Fixed"],["Crash on save"])
    def test_latest(self):
        self.assertEqual(m.latest_release(self.SAMPLE)["version"],"1.2.0")
        self.assertEqual(m.changes_for(self.SAMPLE,"9.9.9"),{})


if __name__ == '__main__':
    unittest.main()
