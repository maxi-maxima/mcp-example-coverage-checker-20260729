import subprocess
import sys
import unittest
from pathlib import Path

from mcp_example_coverage_checker import check_coverage, load_manifest, render_markdown


class MCPExampleCoverageCheckerTests(unittest.TestCase):
    def test_load_manifest_wraps_list(self):
        self.assertEqual(len(load_manifest('[{"name": "a"}]')["tools"]), 1)

    def test_check_coverage_reports_missing_examples(self):
        report = check_coverage({"tools": [{"name": "search", "examples": ["search x"]}, {"name": "review"}]})
        self.assertEqual(report["total_tools"], 2)
        self.assertEqual(report["missing_examples"], ["review"])
        self.assertAlmostEqual(report["coverage"], 0.5)

    def test_render_markdown_includes_status_table(self):
        report = check_coverage({"tools": [{"name": "search", "examples": ["search x"]}, {"name": "review"}]})
        markdown = render_markdown(report)
        self.assertIn("# MCP Example Coverage Report", markdown)
        self.assertIn("| review | 0 | ❌ missing |", markdown)
        self.assertIn("**Coverage:** 50.0%", markdown)

    def test_min_coverage_fails_below_threshold(self):
        result = subprocess.run(
            [sys.executable, "mcp_example_coverage_checker.py", str(Path("examples/input.json")), "--min-coverage", "0.75"],
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("coverage:", result.stdout)

    def test_cli_markdown_format(self):
        result = subprocess.run(
            [sys.executable, "mcp_example_coverage_checker.py", str(Path("examples/input.json")), "--format", "markdown"],
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("| Tool | Examples | Status |", result.stdout)
        self.assertIn("`review`", result.stdout)


if __name__ == "__main__":
    unittest.main()
