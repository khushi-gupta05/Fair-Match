"""Phase 3 orchestration and export checks, using tiny synthetic fixtures."""

import copy
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from fairmatch import evaluation as e, fairness_evaluation as f
from fairmatch.data_validation import ValidationError
from fairmatch.reranking import historical_order


def fixture():
    full = [{'candidate_id': f'c{i:02}', 'job_id': 'j1',
             'is_top_school': '1' if i >= 9 else '0', 'school_category': 'A' if i >= 9 else 'B',
             'tfidf_score': str(1-i/100), 'transformer_score': str(1-i/100),
             'tfidf_rank': str(i+1), 'transformer_rank': str(i+1),
             'human_relevance': str(i % 4), 'original_relevance': str(i % 4), 'unresolved_concerns': '0'}
            for i in range(20)]
    for rank, row in enumerate(historical_order(full, 'block_1_first'), 1):
        row['fairness_aware_rank'] = str(rank)
    pool = copy.deepcopy(full[:12])
    metrics, ranks = e.evaluate_rows(pool)
    baseline = {'metrics': {(r['job_id'], r['model']): r for r in metrics},
                'ranks': {(job, model): [r['candidate_id'] for r in ranks if r['job_id'] == job and r['model'] == model]
                          for job in ('j1',) for model in e.MODELS}}
    return full, pool, baseline


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.decisions = {'selection_cutoff': 10, 'diagnostic_cutoffs': [5, 10],
                          'bootstrap': {'seed': 7, 'replicates': 100}}

    def test_exported_order_is_evaluated_without_resort(self):
        full, pool, base = fixture()
        tables = f.evaluate(full, pool, base, self.decisions)
        for row in tables['utility_per_job']:
            order = [r for r in tables['rankings'] if r['universe'] == 'judged_pool'
                     and r['model'] == row['model'] and r['policy'] == row['policy']]
            labels = [int(r['human_relevance']) for r in sorted(order, key=lambda r: r['rank'])]
            # Independent formulas evaluated directly on the exported positions.
            relevant = sum(x >= 2 for x in labels)
            first = next((i for i, x in enumerate(labels, 1) if x >= 2), None)
            self.assertAlmostEqual(row['reciprocal_rank'], 1/first if first else 0)
            for k in (5, 10):
                hits = sum(x >= 2 for x in labels[:k])
                self.assertAlmostEqual(row[f'precision_at_{k}'], hits/k)
                self.assertAlmostEqual(row[f'pooled_recall_at_{k}'], hits/relevant)
                dcg = sum((2**x-1)/math.log2(i+1) for i, x in enumerate(labels[:k], 1))
                ideal = sum((2**x-1)/math.log2(i+1) for i, x in enumerate(sorted(labels, reverse=True)[:k], 1))
                self.assertAlmostEqual(row[f'ndcg_at_{k}'], dcg/ideal)

    def test_unjudged_is_blank_and_full_utility_not_estimated(self):
        tables = f.evaluate(*fixture(), self.decisions)
        self.assertTrue(tables['unjudged_selected_pairs'])
        self.assertTrue(all(r['universe'] == 'judged_pool' for r in tables['utility_per_job']))
        missing = [r for r in tables['rankings'] if not r['judged']]
        self.assertTrue(missing)
        self.assertTrue(all(r['human_relevance'] == '' for r in missing))
        self.assertTrue(all(r['unjudged_n'] == 0 for r in tables['judgment_coverage'] if r['universe'] == 'judged_pool'))

    def test_baseline_mismatch_fails(self):
        full, pool, base = fixture()
        base['ranks']['j1', 'Transformer'].reverse()
        with self.assertRaises(ValidationError):
            f.evaluate(full, pool, base, self.decisions)

    def test_saved_historical_mismatch_fails(self):
        full, pool, base = fixture()
        full[0]['fairness_aware_rank'] = '1'
        with self.assertRaises(ValidationError):
            f.evaluate(full, pool, base, self.decisions)

    def test_pairing_and_single_job_interval_known_answer(self):
        tables = f.evaluate(*fixture(), self.decisions)
        f.aggregate(tables, self.decisions)
        for row in tables['paired_utility_changes']:
            self.assertEqual(row['eligible_jobs'], 1)
            self.assertAlmostEqual(row['mean_delta'], row['ci95_low'])
            self.assertAlmostEqual(row['mean_delta'], row['ci95_high'])

    def test_pipeline_does_not_mutate_input(self):
        inputs = fixture()
        before = copy.deepcopy(inputs)
        f.evaluate(*inputs, self.decisions)
        self.assertEqual(inputs, before)

    def test_seven_figures_export_all_formats_on_fixture(self):
        from fairmatch.fairness_plots import make_figures
        tables = f.evaluate(*fixture(), self.decisions)
        f.aggregate(tables, self.decisions)
        outputs = make_figures(tables)
        self.assertEqual(len(outputs), 22)  # 7 x PNG/SVG/PDF plus captions; not published.
        for suffix, marker in (('.png', b'\x89PNG'), ('.pdf', b'%PDF'), ('.svg', b'<?xml')):
            files = [data for name, data in outputs.items() if name.endswith(suffix)]
            self.assertEqual(len(files), 7)
            self.assertTrue(all(data.startswith(marker) for data in files))

    def test_pending_decision_prevents_experiment(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'docs').mkdir()
            (root/f.DECISIONS).write_text(json.dumps({'phase3_authorized': True, 'comparisons_approved': False}))
            with self.assertRaisesRegex(ValidationError, 'decision is pending'):
                f.build_results(root)

    def test_frozen_real_inputs_and_join(self):
        decisions = json.loads((ROOT/f.DECISIONS).read_text())
        full, pool, baseline, hashes = f.load_inputs(ROOT, decisions)
        self.assertEqual((len(full), len(pool), len(baseline['metrics'])), (960, 197, 24))
        self.assertTrue(hashes)
        self.assertTrue(all(r['is_top_school'] == str(int(r['school_category'] == 'A')) for r in pool))

    def test_immutable_publication_and_refuse_changed_input(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root/'src'/'fairmatch'
            source.mkdir(parents=True)
            for name in ('fairness', 'reranking', 'fairness_evaluation', 'fairness_plots', 'evaluation', 'data_validation'):
                (source/f'{name}.py').write_text('# fixture\n')
            (root/'input.txt').write_text('frozen')
            summary = {'inputs_sha256': {'input.txt': f.v.sha256(root/'input.txt')}}
            files = {'RESULTS.md': b'fixture', 'figures/sample.svg': b'<svg/>'}
            out = f.publish(root, files, summary)
            self.assertEqual(out, f.publish(root, files, summary))
            (out/'RESULTS.md').write_text('changed')
            with self.assertRaisesRegex(ValidationError, 'refusing overwrite'):
                f.publish(root, files, summary)
            (root/'input.txt').write_text('changed')
            with self.assertRaisesRegex(ValidationError, 'Input changed'):
                f.publish(root, files, summary)


if __name__ == '__main__':
    unittest.main()
