"""Verify that a corrected ticket and a service record change different conclusions."""
from copy import deepcopy
import unittest

from follow_up import load_packet, review, summarize
from reconcile import load_case


class FollowUpTests(unittest.TestCase):
    def setUp(self):
        self.scope, self.tables = load_case()
        self.packet = load_packet()

    def snapshot(self, time):
        return review(self.scope, self.tables, self.packet, f"2026-11-01T{time}+03:00")

    def test_revision_changes_coverage_only(self):
        before, after = self.snapshot("10:59"), self.snapshot("11:00")
        self.assertEqual((before["covered"], after["covered"]), (7, 8))
        self.assertEqual(before["counts"], after["counts"])
        self.assertEqual(after["rows"][-1]["result"], "Unknown")

    def test_escalation_cannot_use_future_evidence(self):
        self.assertEqual(self.snapshot("12:00")["counts"]["Unknown"], 1)
        self.assertEqual(self.snapshot("13:00")["counts"], {"On time": 7, "Late": 1})

    def test_late_removal_remains_late(self):
        self.packet["extra_confirmation"]["removed_at"] = "2026-10-31T18:01+03:00"
        self.assertEqual(self.snapshot("13:00")["counts"]["Late"], 2)

    def test_mismatch_cannot_override_a_different_record(self):
        self.packet["ticket_revision"]["previous_assignment"] = "A04"
        with self.assertRaisesRegex(ValueError, "original ticket"):
            self.snapshot("12:00")

    def test_originals_are_preserved(self):
        original = deepcopy(self.tables)
        self.assertEqual(len(list(summarize(self.scope, self.tables, self.packet))), 4)
        self.assertEqual(self.tables, original)
        self.assertEqual(self.snapshot("09:00")["covered"], 7)

    def test_requires_new_receipt(self):
        self.packet["extra_confirmation"]["received_at"] = "2026-11-01T08:59+03:00"
        with self.assertRaisesRegex(ValueError, "original review"):
            self.snapshot("13:00")
