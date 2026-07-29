import subprocess
import sys
import unittest
from pathlib import Path

from mcp_example_coverage_checker import check_coverage, load_manifest

class MCPExampleCoverageCheckerTests(unittest.TestCase):
    def test_load_manifest_wraps_list(self):
        self.assertEqual(len(load_manifest('[{"name": "a"}]')["tools"]), 1)
    def test_check_coverage_reports_missing_examples(self):
        report = check_coverage({"tools": [{"name": "search", "examples": ["search x"]}, {"name": "review"}]})
        self.assertEqual(report["total_tools"], 2)
        self.assertEqual(report["missing_examples"], ["review"])
        self.assertAlmostEqual(report["coverage"], 0.5)
    def test_min_coverage_fails_below_threshold(self):
        result = subprocess.run(
            [sys.executable, "mcp_example_coverage_checker.py", str(Path("examples/input.json")), "--min-coverage", "0.75"],
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("coverage:", result.stdout)

if __name__ == "__main__":
    unittest.main()
