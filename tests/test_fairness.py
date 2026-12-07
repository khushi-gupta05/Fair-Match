"""Known-answer tests distinguish representation from selection and exposure."""

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from fairmatch.fairness import group_metrics, binary_gaps
from fairmatch.data_validation import ValidationError


def rows(groups):
    return [{'job_id': 'j', 'candidate_id': str(i), 'is_top_school': g, 'school_category': 'A' if g == '1' else 'B'}
            for i, g in enumerate(groups)]


class FairnessTests(unittest.TestCase):
    def test_equal_share_is_not_equal_selection_rate(self):
        metrics = group_metrics(rows('10'+'0'*8), 2)
        a, b = metrics
        self.assertEqual(a['selection_share'], b['selection_share'])
        self.assertAlmostEqual(a['selection_rate'], 1/9)
        self.assertEqual(b['selection_rate'], 1)
        self.assertAlmostEqual(binary_gaps(metrics)['absolute_selection_rate_gap'], 8/9)

    def test_position_exposure_known_answer(self):
        a, b = group_metrics(rows('10'), 2)
        self.assertEqual(b['exposure'], 1)
        self.assertAlmostEqual(a['exposure'], 1/math.log2(3))
        self.assertAlmostEqual(a['exposure_share']+b['exposure_share'], 1)
        self.assertGreater(b['exposure_share'], .5)

    def test_unselected_candidates_remain_in_denominator(self):
        a, b = group_metrics(rows('101010'), 2)
        self.assertEqual(b['exposure_per_candidate'], 1/3)
        self.assertEqual(b['selection_rate'], 1/3)

    def test_absent_group_and_short_population(self):
        metrics = group_metrics(rows('11'), 5)
        self.assertIsNone(metrics[0]['selection_rate'])
        self.assertEqual(metrics[0]['selection_share'], 0)
        self.assertFalse(metrics[0]['eligible_at_k'])
        self.assertIsNone(binary_gaps(metrics)['absolute_selection_rate_gap'])
        self.assertEqual(binary_gaps(metrics)['groups_present'], 1)

    def test_empty_pool(self):
        metrics = group_metrics([], 5)
        self.assertIsNone(metrics[0]['selection_share'])
        self.assertIsNone(binary_gaps(metrics)['representation_deviation'])

    def test_zero_rate_ratio(self):
        metrics = group_metrics(rows('0011'), 2)
        self.assertEqual(binary_gaps(metrics)['selection_rate_ratio_min_max'], 0)

    def test_four_categories_including_absent(self):
        metrics = group_metrics(rows('10'), 1, 'school_category', ('A', 'B', 'C', 'D'))
        self.assertEqual([r['available_n'] for r in metrics], [1, 1, 0, 0])
        self.assertIsNone(metrics[-1]['exposure_per_candidate'])

    def test_reject_invalid_input(self):
        for group_list in ('?',):
            with self.assertRaises(ValidationError):
                group_metrics(rows(group_list), 5)
        with self.assertRaises(ValidationError):
            group_metrics(rows('01'), 0)
        with self.assertRaises(ValidationError):
            group_metrics(rows('01')*2, 2)


if __name__ == '__main__':
    unittest.main()
