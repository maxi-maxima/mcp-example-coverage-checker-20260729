import unittest
from mcp_example_coverage_checker import check_coverage, load_manifest

class MCPExampleCoverageCheckerTests(unittest.TestCase):
    def test_load_manifest_wraps_list(self):
        self.assertEqual(len(load_manifest('[{"name": "a"}]')["tools"]), 1)
    def test_check_coverage_reports_missing_examples(self):
        report = check_coverage({"tools": [{"name": "search", "examples": ["search x"]}, {"name": "review"}]})
        self.assertEqual(report["total_tools"], 2)
        self.assertEqual(report["missing_examples"], ["review"])
        self.assertAlmostEqual(report["coverage"], 0.5)

if __name__ == "__main__":
    unittest.main()
