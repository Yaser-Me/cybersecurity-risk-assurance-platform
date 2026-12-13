"""Synthetic example tests. Exclude these from the planned control test totals."""
import unittest
from pathlib import Path

from reconcile import load_case, reconcile, report


class HandoverTests(unittest.TestCase):
    def setUp(self):
        self.scope, self.tables = load_case()

    def snapshot(self, index=0):
        return reconcile(self.scope, self.tables, self.scope["reviews"][index])

    def test_report_is_reproducible(self):
        self.assertEqual(report(self.scope, self.tables),
                         Path(__file__).with_name("results.md").read_text(encoding="utf-8"))

    def test_ticket_count_does_not_define_population(self):
        r = self.snapshot()
        self.assertEqual((r["tickets"], r["closed"], r["covered"], r["due"]), (8, 8, 7, 8))
        self.assertEqual(r["rows"][2]["tickets"], ["T03", "T08"])
        self.assertFalse(r["rows"][-1]["tickets"])

    def test_late_receipt_preserves_initial_result(self):
        first, second = self.snapshot(), self.snapshot(1)
        self.assertEqual(first["counts"], {"On time": 5, "Late": 1, "Unknown": 2})
        self.assertEqual(second["counts"], {"On time": 6, "Late": 1, "Unknown": 1})
        self.assertEqual([a["id"] for a, b in zip(first["rows"], second["rows"]) if a != b], ["A07"])

    def test_exact_boundary_across_offsets(self):
        item = self.snapshot()["rows"][4]
        self.assertEqual((item["result"], item["at"]), ("On time", "2026-10-31T18:00:00+03:00"))

    def test_same_worker_different_entitlements(self):
        r = self.snapshot()
        self.assertEqual(r["excluded"], {"A09": "Later end", "A10": "Other package"})
        self.assertEqual(r["rows"][5]["result"], "Late")

    def test_retroactive_approval_cannot_change_original_due_list(self):
        self.tables["assignments"][8]["approved_at"] = "2026-10-31T18:05+03:00"
        self.assertEqual(self.snapshot(1)["due"], 9)

    def test_unknown_is_not_late(self):
        self.tables["confirmations"] = []
        self.assertEqual(self.snapshot()["counts"], {"Unknown": 8})

    def test_no_ticket_does_not_erase_confirmation(self):
        self.tables["tickets"].pop(0)
        self.assertEqual(self.snapshot()["rows"][0]["result"], "On time")
        self.assertEqual(self.snapshot()["covered"], 6)

    def test_reject_bad_links_duplicate_or_malformed_data(self):
        for table, field, value in [
            ("tickets", "assignment_id", "unlisted"),
            ("assignments", "assignment_id", "A02"),
            ("assignments", "source_type", "lab_observation"),
            ("confirmations", "assignment_id", "A02"),
            ("confirmations", "received_at", "2026-10-31T08:00+03:00"),
            ("tickets", "closed_at", "2026-10-31T12:00"),
        ]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.scope, self.tables = load_case()
                self.tables[table][0][field] = value
                self.snapshot()

    def test_incomplete_roster_stops_report(self):
        self.tables["assignments"].pop()
        with self.assertRaisesRegex(ValueError, "roster"):
            self.snapshot()

    def test_partial_extension_requires_clarification(self):
        self.tables["assignments"][8]["extension_id"] = ""
        with self.assertRaisesRegex(ValueError, "extension"):
            self.snapshot()

    def test_early_review_cannot_use_later_closure(self):
        self.tables["tickets"][0]["closed_at"] = "2026-10-31T20:05+03:00"
        self.assertEqual(self.snapshot()["closed"], 7)
        self.assertEqual(self.snapshot(1)["closed"], 8)

    def test_misspelled_scope_cannot_silently_shrink_population(self):
        self.tables["assignments"][0]["package"] = "West "
        with self.assertRaisesRegex(ValueError, "package"):
            self.snapshot()

    def test_zulu_time_on_a_boundary(self):
        self.tables["confirmations"][4]["removed_at"] = "2026-10-31T15:00Z"
        self.assertEqual(self.snapshot()["rows"][4]["result"], "On time")

    def test_permission_review_is_separate_from_removal(self):
        import csv
        from reconcile import timestamp
        with Path(__file__).with_name("rights.csv").open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), 5)
        for r in rows:
            self.assertEqual(r["source_type"], "synthetic_scenario")
            self.assertTrue(timestamp(self.scope["reviews"][-1]) < timestamp(r["received_at"])
                            <= timestamp("2026-11-01T09:30+03:00"))
        def keys(kind, state):
            return {(r["worker_id"], r["package"], r["record_set"], r["permission"])
                    for r in rows if r["kind"] == kind and r["state"] == state}
        rights = keys("effective_right", "allowed")
        approved = keys("authorization", "approved")
        self.assertEqual(rights & approved, {("W06", "East", "Jobs", "read")})
        self.assertEqual(rights - approved, {("W06", "West", "Drawings", "read")})
        self.assertEqual(keys("direct_role", "removed"), rights - approved)
        self.assertEqual(self.snapshot(1)["counts"]["Unknown"], 1)
