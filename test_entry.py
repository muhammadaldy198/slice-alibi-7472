import os
import subprocess
import sys
import tempfile
import unittest

EXPECTED = (
    "3:07am. You ate the last slice at 2:41. Your flatmate just "
    "asked where it went. I said nothing. You owe me."
)


class EntryTest(unittest.TestCase):
    def run_grader_style(self):
        tmp = tempfile.mkdtemp()
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        main = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
        subprocess.run(
            [sys.executable, "-P", "-s", main],
            cwd="/", env=env, check=True, timeout=30,
        )
        with open(os.path.join(tmp, "entry.txt"), "rb") as f:
            return f.read()

    def test_exact_line_and_gate(self):
        data = self.run_grader_style()
        text = data.decode("utf-8")
        self.assertEqual(text, EXPECTED)
        self.assertTrue(1 <= len(text) <= 160)
        self.assertNotIn("\n", text)
        self.assertTrue(text.strip())
        self.assertTrue(text.startswith("3:07am."))
        self.assertEqual(len(data), 107)

    def test_deterministic(self):
        self.assertEqual(self.run_grader_style(), self.run_grader_style())


if __name__ == "__main__":
    unittest.main()
