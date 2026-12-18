"""Tests for ffxiv_picker.cli."""

import io
import unittest
from unittest.mock import patch

from ffxiv_picker import cli


class TestRunListDCs(unittest.TestCase):
    def test_prints_data_centers(self):
        out = io.StringIO()
        with patch("sys.stdout", out), patch.object(cli, "run_list_dcs") as mock:
            mock.return_value = 0
            result = cli.main(["--list-dcs"])
        self.assertEqual(result, 0)
        mock.assert_called_once()


class TestNonInteractiveMissingArgs(unittest.TestCase):
    def test_requires_all_three(self):
        with patch("sys.stderr", new_callable=io.StringIO) as err:
            result = cli.main(["--language", "English", "--population", "High"])
        self.assertEqual(result, 2)
        self.assertIn("requires", err.getvalue())


class TestNonInteractiveValid(unittest.TestCase):
    def test_runs_and_reports(self):
        out = io.StringIO()
        with patch("sys.stdout", out):
            result = cli.main(
                ["--language", "English", "--population", "High", "--play-style", "casual"]
            )
        self.assertEqual(result, 0)
        output = out.getvalue()
        self.assertIn("Recommendation Report", output)
        self.assertIn("Asdale Dynamics, LLC", output)


class TestVersion(unittest.TestCase):
    def test_prints_version(self):
        out = io.StringIO()
        with patch("sys.stdout", out), self.assertRaises(SystemExit) as ctx:
            cli.main(["--version"])
        self.assertEqual(ctx.exception.code, 0)
        self.assertIn("ffxiv-picker 1.0.0", out.getvalue())


if __name__ == "__main__":
    unittest.main()
