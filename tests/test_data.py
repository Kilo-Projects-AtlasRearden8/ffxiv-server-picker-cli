"""Tests for ffxiv_picker.data."""

import unittest

from ffxiv_picker.data import (
    load_data_centers,
    find_data_center,
    DataCenter,
)


class TestLoadDataCenters(unittest.TestCase):
    def test_returns_nonempty_list(self):
        dcs = load_data_centers()
        self.assertGreater(len(dcs), 0)

    def test_every_entry_has_required_fields(self):
        for dc in load_data_centers():
            self.assertIsInstance(dc, DataCenter)
            self.assertTrue(dc.name)
            self.assertTrue(dc.region)
            self.assertTrue(dc.location)
            self.assertGreater(len(dc.worlds), 0)
            self.assertTrue(dc.language)
            self.assertIn(dc.population, ("High", "Medium", "Low"))
            self.assertGreater(len(dc.play_styles), 0)
            self.assertTrue(dc.description)

    def test_includes_north_american_centers(self):
        names = {dc.name for dc in load_data_centers()}
        self.assertIn("Aether", names)
        self.assertIn("Crystal", names)
        self.assertIn("Primal", names)
        self.assertIn("Dynamis", names)

    def test_includes_european_centers(self):
        names = {dc.name for dc in load_data_centers()}
        self.assertIn("Chaos", names)
        self.assertIn("Light", names)

    def test_known_worlds_present(self):
        dcs_by_name = {dc.name: dc for dc in load_data_centers()}
        self.assertIn("Adamantoise", dcs_by_name["Aether"].worlds)
        self.assertIn("Balmung", dcs_by_name["Crystal"].worlds)
        self.assertIn("Behemoth", dcs_by_name["Primal"].worlds)
        self.assertIn("Cerberus", dcs_by_name["Chaos"].worlds)


class TestFindDataCenter(unittest.TestCase):
    def test_finds_by_name_case_insensitive(self):
        dc = find_data_center("aether")
        self.assertEqual(dc.name, "Aether")

    def test_raises_for_unknown(self):
        with self.assertRaises(ValueError):
            find_data_center("NotADataCenter")


if __name__ == "__main__":
    unittest.main()
