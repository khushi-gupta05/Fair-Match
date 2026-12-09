"""Independent NumPy/sklearn checks using the existing optional research environment."""

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from fairmatch import evaluation as e

AVAILABLE = all(importlib.util.find_spec(name) is not None for name in ("numpy", "sklearn"))


@unittest.skipUnless(AVAILABLE, "Independent checks need the existing NumPy/sklearn environment")
class IndependentReferenceTests(unittest.TestCase):
    def test_all_actual_job_metrics_against_independent_reference(self):
        import numpy as np
        from sklearn.metrics import ndcg_score

        decisions = json.loads((ROOT / e.DECISIONS).read_text())
        rows, _ = e.load_snapshot(ROOT, decisions)
        actual, _ = e.evaluate_rows(rows)
        jobs = sorted({r["job_id"] for r in rows})
        checked = 0
        for job in jobs:
            pool = [r for r in rows if r["job_id"] == job]
            for model, (score_column, rank_column) in e.MODELS.items():
                scores = np.array([float(r[score_column]) for r in pool])
                original_ranks = np.array([int(r[rank_column]) for r in pool])
                ids = np.array([r["candidate_id"] for r in pool])
                labels = np.array([int(r["human_relevance"]) for r in pool])
                order = np.lexsort((ids, original_ranks, -scores))
                ranked_labels = labels[order]
                relevant = ranked_labels >= 2
                positions = np.flatnonzero(relevant)
                expected = {"reciprocal_rank": 1 / (positions[0]+1) if len(positions) else 0.0}
                for k in (5, 10):
                    expected[f"precision_at_{k}"] = relevant[:k].mean()
                    expected[f"pooled_recall_at_{k}"] = relevant[:k].sum() / relevant.sum()
                    # sklearn takes gains directly, not exponential raw relevance.
                    # Distinct synthetic rank scores encode the approved tie-broken order.
                    expected[f"ndcg_at_{k}"] = ndcg_score(
                        (2.0**ranked_labels-1)[None, :],
                        np.arange(len(pool), 0, -1)[None, :], k=k, ignore_ties=True)
                result = next(r for r in actual if r["job_id"] == job and r["model"] == model)
                for metric, value in expected.items():
                    with self.subTest(job=job, model=model, metric=metric):
                        self.assertAlmostEqual(result[metric], value, places=12)
                    checked += 1
        self.assertEqual(checked, 168)

    def test_percentile_matches_numpy(self):
        import numpy as np
        values = [0.0, .1, -.3, 1.0, .5, .7, .05]
        for q in (.025, .5, .975):
            self.assertAlmostEqual(e.percentile(values, q), float(np.quantile(values, q, method="linear")), places=14)


if __name__ == "__main__":
    unittest.main()
