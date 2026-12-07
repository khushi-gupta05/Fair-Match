"""Known-answer metric and frozen-input tests; no model or plotting work."""

import hashlib
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from fairmatch import evaluation as e
from fairmatch.data_validation import ValidationError


def rows_for(labels, job="j1"):
    return [{"candidate_id": f"{job}_c{i:02}", "job_id": job,
             "human_relevance": str(label), "original_relevance": str(label),
             "tfidf_score": str(1-i/100), "transformer_score": str(1-i/100),
             "tfidf_rank": str(i+1), "transformer_rank": str(i+1), "unresolved_concerns": "0"}
            for i, label in enumerate(labels)]


class MetricTests(unittest.TestCase):
    def test_idcg_uses_labels_outside_top_k(self):
        scores, _ = e.metrics_for_labels([3, 0, 2, 1, 3], (2,))
        self.assertAlmostEqual(scores["ndcg_at_2"], 7/(7+7/math.log2(3)))
        self.assertEqual(scores["precision_at_2"], .5)
        self.assertAlmostEqual(scores["pooled_recall_at_2"], 1/3)
        self.assertEqual(scores["reciprocal_rank"], 1)

    def test_nontrivial_dcg_and_rr(self):
        scores, _ = e.metrics_for_labels([0, 1, 2, 3], (3,))
        self.assertAlmostEqual(scores["ndcg_at_3"], (1/math.log2(3)+3/2)/(7+3/math.log2(3)+1/2))
        self.assertAlmostEqual(scores["reciprocal_rank"], 1/3)
        self.assertAlmostEqual(scores["precision_at_3"], 1/3)
        self.assertEqual(scores["pooled_recall_at_3"], .5)

    def test_mrr_looks_beyond_ten(self):
        scores, _ = e.metrics_for_labels([0]*10+[2])
        self.assertAlmostEqual(scores["reciprocal_rank"], 1/11)
        self.assertEqual(scores["precision_at_10"], 0)
        self.assertEqual(scores["pooled_recall_at_10"], 0)

    def test_no_binary_positives_can_still_have_graded_gain(self):
        scores, reasons = e.metrics_for_labels([1]*10)
        self.assertEqual(scores["precision_at_5"], 0)
        self.assertIsNone(scores["pooled_recall_at_5"])
        self.assertEqual(scores["reciprocal_rank"], 0)
        self.assertEqual(scores["ndcg_at_5"], 1)
        self.assertEqual(reasons["pooled_recall_at_5"], "no_binary_relevant_judgments")

    def test_zero_gain_and_empty_pool(self):
        scores, _ = e.metrics_for_labels([0]*10)
        self.assertIsNone(scores["ndcg_at_10"])
        self.assertEqual(scores["reciprocal_rank"], 0)
        scores, _ = e.metrics_for_labels([])
        self.assertTrue(all(value is None for value in scores.values()))

    def test_short_pool_not_silently_truncated(self):
        scores, reasons = e.metrics_for_labels([3, 2, 1])
        self.assertIsNone(scores["precision_at_5"])
        self.assertEqual(reasons["precision_at_5"], "fewer_judgments_than_cutoff")
        self.assertEqual(scores["reciprocal_rank"], 1)

    def test_invalid_labels_and_cutoffs_rejected(self):
        for labels in ([4], [-1], [2.0], [True], [None]):
            with self.subTest(labels=labels), self.assertRaises(ValidationError):
                e.metrics_for_labels(labels)
        for k in (0, -1, 1.5, True):
            with self.assertRaises(ValidationError):
                e.metrics_for_labels([3], (k,))

    def test_tie_order_uses_original_rank_not_input_order_or_labels(self):
        rows = rows_for([0, 3, 1])
        for row in rows:
            row["tfidf_score"] = "0.5"
        ordered = e.rank_pool(list(reversed(rows)), "TF-IDF")
        self.assertEqual([r["human_relevance"] for r in ordered], ["0", "3", "1"])

    def test_evaluation_preserves_original_ranks_and_labels(self):
        rows = rows_for([3]*10)
        for i, row in enumerate(rows):
            row["tfidf_rank"] = str(2*i+1)
        before = json.dumps(rows)
        per_job, ranked = e.evaluate_rows(list(reversed(rows)))
        self.assertEqual(json.dumps(rows), before)
        self.assertEqual([r["original_rank"] for r in ranked[:10]], [str(2*i+1) for i in range(10)])
        self.assertEqual([r["pooled_rank"] for r in ranked[:10]], list(range(1, 11)))
        self.assertEqual(per_job[0]["ndcg_at_10"], 1)

    def test_bad_pairs_scores_labels_ranks_fail(self):
        for field, value in (("tfidf_score", "nan"), ("human_relevance", ""),
                             ("original_relevance", "1"), ("tfidf_rank", "0")):
            rows = rows_for([3]*10)
            rows[0][field] = value
            with self.subTest(field=field), self.assertRaises(ValidationError):
                e.evaluate_rows(rows)
        rows = rows_for([3]*10)
        with self.assertRaises(ValidationError):
            e.evaluate_rows(rows+[rows[0]])
        rows[1]["tfidf_rank"] = rows[0]["tfidf_rank"]
        with self.assertRaises(ValidationError):
            e.evaluate_rows(rows)

    def test_macro_is_per_job_and_bootstrap_is_paired(self):
        rows = rows_for([3]*10, "small")+rows_for([0, 0]+[3]*18, "large")
        per_job, _ = e.evaluate_rows(rows)
        macro, comparisons, _ = e.summarize(per_job, 100, 42)
        rr = next(r for r in macro if r["metric"] == "reciprocal_rank")
        self.assertAlmostEqual(rr["mean"], (1+1/3)/2)
        self.assertTrue(all(r["ci95_low"] == r["ci95_high"] == 0 for r in comparisons))
        self.assertEqual(e.summarize(per_job, 100, 42), (macro, comparisons, e.summarize(per_job, 100, 42)[2]))

    def test_eligibility_and_undefined_macro(self):
        per_job, _ = e.evaluate_rows(rows_for([0]*10))
        macro, _, _ = e.summarize(per_job, 20, 42)
        recall = next(r for r in macro if r["metric"] == "pooled_recall_at_5")
        self.assertIsNone(recall["mean"])
        self.assertEqual(recall["eligible_jobs"], 0)
        per_job[0]["precision_at_5"] = None
        with self.assertRaisesRegex(ValidationError, "different eligible jobs"):
            e.summarize(per_job, 20, 42)

    def test_percentile_linear_interpolation(self):
        self.assertAlmostEqual(e.percentile([3, 0, 1, 2], .25), .75)
        self.assertEqual(e.percentile([1]*10, .975), 1)


class FrozenPoolTests(unittest.TestCase):
    def test_actual_frozen_pool_and_metric_ranges(self):
        decisions = json.loads((ROOT / e.DECISIONS).read_text())
        rows, _ = e.load_snapshot(ROOT, decisions)
        self.assertEqual(len(rows), 197)
        per_job, ranked = e.evaluate_rows(rows)
        self.assertEqual(len(per_job), 24)
        self.assertEqual(len(ranked), 394)
        self.assertTrue(all(r[m] is not None and 0 <= r[m] <= 1 for r in per_job for m in e.METRICS))

    def test_tampered_snapshot_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "snapshot").mkdir()
            (root / "input.csv").write_text("modified")
            manifest = {"phase_1_complete": True, "phase_2_readiness": "READY",
                        "inputs_sha256": {"input.csv": hashlib.sha256(b"original").hexdigest()}, "outputs_sha256": {}}
            (root / "snapshot/manifest.json").write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValidationError, "input changed"):
                e.load_snapshot(root, {"phase1_snapshot": "snapshot"})


if __name__ == "__main__":
    unittest.main()
