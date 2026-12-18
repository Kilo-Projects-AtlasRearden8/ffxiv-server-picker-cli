"""Tests for ffxiv_picker.picker."""

import unittest

from ffxiv_picker import picker
from ffxiv_picker.data import (
    LANG_ENGLISH,
    LANG_JAPANESE,
)


class TestValidateLanguage(unittest.TestCase):
    def test_accepts_english(self):
        self.assertEqual(picker.validate_language("english"), LANG_ENGLISH)
        self.assertEqual(picker.validate_language("English"), LANG_ENGLISH)

    def test_accepts_japanese(self):
        self.assertEqual(picker.validate_language("JAPANESE"), LANG_JAPANESE)

    def test_rejects_invalid(self):
        with self.assertRaises(ValueError):
            picker.validate_language("French")


class TestValidatePopulation(unittest.TestCase):
    def test_accepts_valid_tiers(self):
        self.assertEqual(picker.validate_population("high"), "High")
        self.assertEqual(picker.validate_population("MEDIUM"), "Medium")
        self.assertEqual(picker.validate_population("Low"), "Low")

    def test_rejects_invalid(self):
        with self.assertRaises(ValueError):
            picker.validate_population("Extreme")


class TestValidatePlayStyles(unittest.TestCase):
    def test_defaults_to_casual_when_empty(self):
        self.assertEqual(picker.validate_play_styles([]), ["casual"])

    def test_normalizes_and_deduplicates(self):
        self.assertEqual(
            picker.validate_play_styles(["Casual", "CASUAL", "social"]),
            ["casual", "social"],
        )

    def test_ignores_invalid_styles(self):
        result = picker.validate_play_styles(["casual", "nonsense"])
        self.assertEqual(result, ["casual"])


class TestRecommend(unittest.TestCase):
    def test_english_high_population_returns_na_centers(self):
        results = picker.recommend(
            LANG_ENGLISH, "High", ["casual"], region="North America"
        )
        self.assertGreater(len(results), 0)
        names = [dc.name for dc, _ in results]
        self.assertIn("Aether", names)

    def test_japanese_returns_japan_centers(self):
        results = picker.recommend(LANG_JAPANESE, "High", ["casual"], region="Japan")
        self.assertGreater(len(results), 0)
        for dc, _ in results:
            self.assertEqual(dc.region, "Japan")

    def test_score_is_between_one_and_three(self):
        results = picker.recommend(LANG_ENGLISH, "High", ["casual"])
        for _, score in results:
            self.assertGreaterEqual(score, 1)
            self.assertLessEqual(score, 3)

    def test_results_sorted_by_score_desc(self):
        results = picker.recommend(LANG_ENGLISH, "High", ["casual", "raid"])
        scores = [score for _, score in results]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_low_population_english_returns_materia(self):
        # Materia is the only English, Low-population data center.
        results = picker.recommend(LANG_ENGLISH, "Low", ["casual"])
        names = [dc.name for dc, _ in results]
        self.assertIn("Materia", names)

    def test_region_filter_excludes_others(self):
        results = picker.recommend(
            LANG_ENGLISH, "High", ["casual"], region="Europe"
        )
        for dc, _ in results:
            self.assertEqual(dc.region, "Europe")


if __name__ == "__main__":
    unittest.main()
