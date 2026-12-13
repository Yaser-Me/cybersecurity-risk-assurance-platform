"""R1 tests. The baseline expectation was also checked with a separate binary comparison."""
import json
import unittest

from compare import HERE, compare, verify_sources


class RestoreComparison(unittest.TestCase):
    def setUp(self):
        self.r = json.loads((HERE / "observation.json").read_text(encoding="utf-8"))
        self.items = self.r["after"]["items"]

    def test_recorded_case_matches_separate_comparison(self):
        self.assertEqual(compare(self.r), ("match", "3 of 3 files"))
        verify_sources(self.r, HERE.parents[1])

    def test_order_is_irrelevant(self):
        self.items.reverse()
        self.assertEqual(compare(self.r)[0], "match")

    def test_mismatch_even_when_length_unchanged(self):
        self.items[0]["sha256"] = "b" * 64
        self.assertEqual(compare(self.r), ("mismatch", "different dispatch-decision.pdf"))

    def test_missing_does_not_assert_loss(self):
        self.items.pop()
        self.assertEqual(compare(self.r), ("unresolved", "unconfirmed render_brief.py"))

    def test_both_mismatch_and_missing_are_visible(self):
        self.items.pop()
        self.items[0]["bytes"] = 0
        self.assertEqual(compare(self.r), ("mismatch",
                         "different dispatch-decision.pdf | unconfirmed render_brief.py"))

    def test_equal_row_counts_can_conceal_duplicate(self):
        self.items[-1] = self.items[0]
        self.assertEqual(compare(self.r)[0], "unresolved")

    def test_both_manifests_omit_the_same_item(self):
        self.r["before"]["items"].pop()
        self.items.pop()
        self.assertEqual(compare(self.r), ("unresolved", "invalid baseline"))

    def test_different_run_or_wrong_sequence(self):
        for k, v in [("run", "a" * 32), ("at", self.r["before"]["at"]), ("at", None)]:
            with self.subTest(key=k):
                modified = {**self.r, "after": {**self.r["after"], k: v}}
                self.assertEqual(compare(modified)[0], "unresolved")

    def test_simulated_record_cannot_replace_local_observation(self):
        self.r["purpose"] = "synthetic_scenario"
        self.assertEqual(compare(self.r)[0], "unresolved")
