"""Tests for ffxiv_picker.report."""

import unittest

from ffxiv_picker import report
from ffxiv_picker.data import load_data_centers, find_data_center


class TestFormatRecommendation(unittest.TestCase):
    def test_empty_results_message(self):
        text = report.format_recommendation(
            "English", "Low", ["raid"], [], region="North America"
        )
        self.assertIn("Recommendation Report", text)
        self.assertIn("No data centers matched", text)
        self.assertIn("Asdale Dynamics, LLC", text)

    def test_populated_results(self):
        aether = find_data_center("Aether")
        results = [(aether, 3)]
        text = report.format_recommendation(
            "English", "High", ["casual", "social"], results
        )
        self.assertIn("Recommendation Report", text)
        self.assertIn("Aether", text)
        self.assertIn("score 3/3", text)
        self.assertIn("Your preferences:", text)
        self.assertIn("Next steps:", text)
        self.assertIn("Local-first. No network, no accounts, no secrets.", text)

    def test_header_formatting(self):
        h = report.header("Title")
        self.assertIn("Title", h)
        self.assertIn("=====", h)

    def test_write_report_creates_file(self):
        import tempfile
        import os

        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "report.txt")
            report.write_report(path, "hello report")
            self.assertTrue(os.path.exists(path))
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), "hello report")


if __name__ == "__main__":
    unittest.main()
