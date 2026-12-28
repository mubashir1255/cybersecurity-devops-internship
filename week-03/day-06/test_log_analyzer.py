import subprocess
import sys
import unittest
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent


class LogAnalyzerTests(unittest.TestCase):
    def run_analyzer(self, threshold):
        result = subprocess.run(
            [sys.executable, "log_analyzer.py", "auth-day6.log",
             "--min-failures", str(threshold)],
            cwd=LAB_DIR,
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.splitlines()

    def test_counts_failures_without_counting_successes(self):
        self.assertEqual(self.run_analyzer(1), [
            "192.0.2.10: 3 failed attempts",
            "192.0.2.20: 1 failed attempts",
        ])

    def test_includes_ip_at_threshold(self):
        self.assertEqual(self.run_analyzer(3), [
            "192.0.2.10: 3 failed attempts",
        ])

    def test_outputs_nothing_when_no_ip_qualifies(self):
        self.assertEqual(self.run_analyzer(4), [])
