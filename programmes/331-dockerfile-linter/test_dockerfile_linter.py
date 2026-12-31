import unittest
import dockerfile_linter as m


class TestDockerfileLinter(unittest.TestCase):
    def test_flags_smells(self):
        findings=m.lint_dockerfile("FROM python:latest\nCOPY . /app\nCMD python app.py\n")
        rules={f["rule"] for f in findings}
        self.assertTrue({"latest-tag","copy-all","shell-cmd","no-user"}.issubset(rules))
    def test_clean(self):
        text="FROM python:3.12-slim\nWORKDIR /app\nCOPY requirements.txt .\nUSER app\nCMD [\"python\",\"app.py\"]\n"
        self.assertEqual(m.lint_dockerfile(text),[])


if __name__ == '__main__':
    unittest.main()
