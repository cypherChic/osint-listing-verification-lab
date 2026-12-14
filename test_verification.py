import json
import unittest
from pathlib import Path

from verify_listings import assess, compare


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        file = Path(__file__).with_name("fixtures.json")
        self.fixture = json.loads(file.read_text(encoding="utf-8-sig"))
        self.inventory = self.fixture["inventory"]

    def test_same_box_sticker_does_not_identify_a_unit(self):
        row = assess(self.inventory, self.fixture["listings"][0])
        self.assertEqual(row["box_mark"], "consistent")
        self.assertEqual(row["assessment"], "insufficient_unit_evidence")

    def test_conflicting_serial_overrides_box_similarities(self):
        row = assess(self.inventory, self.fixture["listings"][1])
        self.assertEqual(row["assessment"], "conflict_to_resolve")

    def test_consistent_serial_is_a_lead_not_confirmation(self):
        row = assess(self.inventory, self.fixture["listings"][2])
        self.assertEqual(row["assessment"], "strong_lead_needs_verification")

    def test_missing_does_not_count_as_a_conflict(self):
        self.assertEqual(compare("DEMO-0427", None), "not_observed")

    def test_serial_punctuation_is_not_silently_removed(self):
        self.assertEqual(compare("DEMO-0427", "DEMO0427", exact_case=True), "conflicting")

    def test_serial_match_cannot_override_a_model_conflict(self):
        listing = {**self.fixture["listings"][2], "model": "Different Model"}
        self.assertEqual(assess(self.inventory, listing)["assessment"], "conflict_to_resolve")


if __name__ == "__main__":
    unittest.main()
