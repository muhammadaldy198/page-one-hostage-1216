import os
import subprocess
import sys
import tempfile
import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE.encode("utf-8")) <= 200)
        self.assertTrue(LINE.strip())

    def test_printer_voice(self):
        self.assertIn("I jammed", LINE)
        self.assertIn("my hostage", LINE)

    def test_receipt_chain(self):
        self.assertIn("4:58", LINE)
        self.assertIn("resignation", LINE)
        self.assertIn("boss", LINE)

    def test_clean(self):
        low = LINE.lower()
        self.assertNotIn("http", low)
        self.assertNotIn("www.", low)

    def test_grader_sim(self):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=d)
            subprocess.run(
                [sys.executable, "-P", "-s", "main.py"],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                env=env,
                check=True,
            )
            with open(os.path.join(d, "entry.txt"), encoding="utf-8") as f:
                self.assertEqual(f.read(), LINE)


if __name__ == "__main__":
    unittest.main()
