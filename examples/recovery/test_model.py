"""Arithmetic and input checks only. Exclude these tests from assessment targets."""

import unittest

from model import estimate, load_inputs, scenarios


class DispatchModel(unittest.TestCase):
    def setUp(self):
        self.a = load_inputs()

    def test_published_comparisons(self):
        self.assertEqual([result for _, result in scenarios(self.a)],
                         [(270, -30), (270, -30), (210, 30), (240, 0), (255, -15)])

    def test_later_backup_blocks_both_restores(self):
        self.assertEqual(estimate({**self.a, "backup_ready": 125}, parallel=True), (245, -5))

    def test_early_backup_omits_impossible_acceleration(self):
        results = dict(scenarios({**self.a, "backup_ready": 15}))
        self.assertEqual(len(results), 4)
        self.assertEqual(results["Two specialists"], (210, 30))

    def test_longer_drawing_restore_controls_parallel_duration(self):
        self.assertEqual(estimate({**self.a, "drawings_restore": 120}, parallel=True), (240, 0))

    def test_data_loss_tolerance_has_no_effect_on_elapsed_time(self):
        self.assertEqual(estimate({**self.a, "rpo": 0}), estimate(self.a))

    def test_missing_duration_cannot_be_treated_as_zero(self):
        del self.a["dispatch_validation"]
        with self.assertRaisesRegex(ValueError, "dispatch_validation"):
            estimate(self.a)

    def test_invalid_values(self):
        for bad in (None, -5, True, 0, "90"):
            with self.subTest(value=bad), self.assertRaises(ValueError):
                estimate({**self.a, "identity_ready": bad})

    def test_scope_and_units(self):
        for change in ({"source_type": "lab_observation"}, {"unit": "hours"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                estimate({**self.a, **change})

    def test_inconsistent_targets(self):
        with self.assertRaisesRegex(ValueError, "disruption tolerance"):
            estimate({**self.a, "maximum_tolerable_disruption": 180})
