"""Quota invariants, deficits, ordering and small exhaustive optimality checks."""

import copy
import itertools
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from fairmatch.reranking import rerank, historical_order
from fairmatch.data_validation import ValidationError


def candidates(groups):
    return [{'candidate_id': f'c{i:02}', 'job_id': 'j', 'is_top_school': g,
             'school_category': 'A' if g == '1' else 'B',
             'tfidf_score': str(1-i/100), 'transformer_score': str(1-i/100),
             'tfidf_rank': str(i+1), 'transformer_rank': str(i+1)}
            for i, g in enumerate(groups)]


class RerankingTests(unittest.TestCase):
    def test_equal_top_ten_and_score_order(self):
        rows = candidates('0000000011111111')
        ordered, d = rerank(rows, 'Transformer', 'equal')
        self.assertEqual([r['candidate_id'] for r in ordered[:10]],
                         ['c00', 'c01', 'c02', 'c03', 'c04', 'c08', 'c09', 'c10', 'c11', 'c12'])
        self.assertEqual((d['selected_0'], d['selected_1']), (5, 5))
        self.assertEqual(ordered[10]['candidate_id'], 'c05')

    def test_deficit_fills_best_remaining(self):
        ordered, d = rerank(candidates('100000000000'), 'TF-IDF', 'equal')
        self.assertEqual(len(ordered), 12)
        self.assertEqual((d['selected_1'], d['selected_0'], d['deficit_1']), (1, 9, 4))
        self.assertEqual(ordered[:10], candidates('100000000000')[:10])

    def test_proportional_uses_available_population(self):
        _, d = rerank(candidates('1'*3+'0'*17), 'Transformer', 'proportional')
        self.assertEqual((d['target_1'], d['target_0']), (2, 8))  # tied fractional seat: better head

    def test_odd_k_tie_uses_score_not_group_id(self):
        for group in ('0', '1'):
            _, d = rerank(candidates(group*5+str(1-int(group))*5), 'Transformer', 'equal', 5)
            self.assertEqual(d[f'target_{group}'], 3)

    def test_empty_single_and_small_population(self):
        self.assertEqual(rerank([], 'Transformer', 'equal')[0], [])
        for groups in ('1', '00', '010'):
            rows = candidates(groups)
            ordered, d = rerank(rows, 'Transformer', 'equal')
            self.assertEqual(ordered, rows)
            self.assertEqual(d['shortfall_total'], 10-len(rows))

    def test_absent_group_is_explicit_deficit(self):
        _, d = rerank(candidates('0'*20), 'Transformer', 'equal')
        self.assertEqual(d['deficit_1'], 5)
        _, d = rerank(candidates('0'*20), 'Transformer', 'proportional')
        self.assertEqual(d['deficit_1'], 0)

    def test_ties_and_permutation_are_deterministic(self):
        rows = candidates('010101010101')
        for r in rows:
            r['transformer_score'] = '.5'
        original = copy.deepcopy(rows)
        expected, _ = rerank(rows, 'Transformer', 'equal')
        random.Random(10).shuffle(rows)
        actual, _ = rerank(rows, 'Transformer', 'equal')
        self.assertEqual(actual, expected)
        self.assertEqual(sorted(rows, key=lambda r: r['candidate_id']), original)

    def test_labels_cannot_influence_ranking(self):
        rows = candidates('010101010101')
        before = [r['candidate_id'] for r in rerank(rows, 'Transformer', 'equal')[0]]
        for i, r in enumerate(rows):
            r['human_relevance'] = str(i % 4)
        self.assertEqual(before, [r['candidate_id'] for r in rerank(rows, 'Transformer', 'equal')[0]])

    def test_invalid_inputs(self):
        for k in (0, -1, 1.5, True):
            with self.assertRaises(ValidationError):
                rerank(candidates('01'), 'Transformer', 'equal', k)
        for change in ({'is_top_school': '?'}, {'transformer_score': 'nan'}, {'transformer_rank': '0'}):
            rows = candidates('01')
            rows[0].update(change)
            with self.assertRaises(ValidationError):
                rerank(rows, 'Transformer', 'equal')
        rows = candidates('01')
        with self.assertRaises(ValidationError):
            rerank(rows+rows, 'Transformer', 'equal')
        rows[0]['job_id'] = 'other'
        with self.assertRaises(ValidationError):
            rerank(rows, 'Transformer', 'equal')

    def test_exhaustive_small_populations(self):
        for groups in itertools.product('01', repeat=6):
            rows = candidates(groups)
            for k in (1, 3, 5, 7):
                for policy in ('equal', 'proportional'):
                    ordered, d = rerank(rows, 'Transformer', policy, k)
                    self.assertEqual(set(r['candidate_id'] for r in ordered), set(r['candidate_id'] for r in rows))
                    self.assertEqual(len(ordered), len(rows))
                    self.assertEqual(sum(d[f'selected_{g}'] for g in ('0', '1')), min(k, len(rows)))
                    # Brute-force all sets with the achieved group counts; best summed score must agree.
                    subsets = [s for s in itertools.combinations(rows, min(k, len(rows)))
                               if sum(r['is_top_school'] == '1' for r in s) == d['selected_1']]
                    best = max(sum(float(r['transformer_score']) for r in s) for s in subsets)
                    self.assertAlmostEqual(sum(float(r['transformer_score']) for r in ordered[:k]), best)

    def test_historical_membership_same_order_different(self):
        rows = candidates('0'*8+'1'*8)
        orders = [historical_order(rows, name) for name in ('score_ordered', 'alternate_0_first', 'block_1_first')]
        self.assertEqual(len({tuple(r['candidate_id'] for r in x[:10]) for x in orders}), 3)
        self.assertTrue(all({r['candidate_id'] for r in x[:10]} == {r['candidate_id'] for r in orders[0][:10]} for x in orders))


if __name__ == '__main__':
    unittest.main()
