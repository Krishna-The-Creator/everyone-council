import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = next(ROOT.glob("skills/*/scripts/council_log.py"), ROOT / "missing.py")


class CouncilLogTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.log = os.path.join(self.tmp.name, "sub", "decisions.jsonl")

    def run_log(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--file", self.log, *args],
            capture_output=True, text=True)

    def add(self, confidence="70", check="2030-01-10"):
        return self.run_log("add", "--question", "Raise price?", "--decision", "Test it",
                            "--prediction", "Orders stay above 10 a week",
                            "--confidence", confidence, "--check", check,
                            "--stop", "Orders below 7")

    def test_add_creates_file_and_numbers_entries(self):
        self.assertEqual(self.add().stdout.strip(), "1")
        self.assertEqual(self.add().stdout.strip(), "2")
        with open(self.log, encoding="utf-8") as f:
            self.assertIsNone(json.loads(f.readline())["outcome"])

    def test_rejects_bad_confidence_and_date(self):
        self.assertNotEqual(self.add(confidence="140").returncode, 0)
        self.assertNotEqual(self.add(check="next week").returncode, 0)
        self.assertFalse(os.path.exists(self.log))

    def test_due_lists_only_open_entries_up_to_date(self):
        self.add(check="2030-01-10")
        self.add(check="2030-03-01")
        out = self.run_log("due", "--today", "2030-02-01").stdout
        self.assertIn("#1", out)
        self.assertNotIn("#2", out)

    def test_resolve_then_score(self):
        self.add(confidence="80")
        self.add(confidence="60")
        self.assertEqual(self.run_log("resolve", "1", "yes").returncode, 0)
        self.assertEqual(self.run_log("resolve", "2", "no").returncode, 0)
        out = self.run_log("score").stdout
        self.assertIn("resolved: 2", out)
        self.assertIn("came true: 50%", out)
        self.assertIn("average confidence: 70%", out)
        self.assertIn("brier: 0.200", out)

    def test_resolve_unknown_or_twice_fails(self):
        self.add()
        self.assertNotEqual(self.run_log("resolve", "9", "yes").returncode, 0)
        self.run_log("resolve", "1", "yes")
        self.assertNotEqual(self.run_log("resolve", "1", "no").returncode, 0)

    def test_non_english_text_on_a_legacy_console(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        base = [sys.executable, str(SCRIPT), "--file", self.log]
        text = "\u0c05\u0c2e\u0c4d\u0c2e\u0c15\u0c3e\u0c32\u0c41 \u2265 3"
        subprocess.run(base + ["add", "--question", text, "--decision", text, "--prediction", text,
                               "--confidence", "50", "--check", "2030-01-01", "--stop", text],
                       env=env, check=True, capture_output=True)
        result = subprocess.run(base + ["due", "--today", "2030-01-02"], env=env, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        self.assertIn(text, result.stdout.decode("utf-8"))

    def test_score_with_nothing_resolved(self):
        self.assertIn("resolved: 0", self.run_log("score").stdout)


if __name__ == "__main__":
    unittest.main()
