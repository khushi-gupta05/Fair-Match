"""Phase 1 pooled join, approval, concern logging and preservation regressions."""

import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from fairmatch import data_validation as v
from fairmatch import pooled_dataset as p


def table(rows):
    return v.Table("fixture", list(rows[0]), rows, [])


def annotation(label="0", note="Not relevant: no supported skills."):
    return {"candidate_id": "c1", "job_id": "j1", "resume_text": "python sql",
            "job_text": "python sql flask", "human_relevance": label, "annotation_notes": note}


class PooledJoinTests(unittest.TestCase):
    def setUp(self):
        self.row = annotation()
        self.pred = self.row | {"tfidf_score": "0.2", "transformer_score": "0.5"}

    def test_technical_readiness_requires_complete_scores_and_enough_judgments(self):
        row = {"job_id": "j1", "judged_pairs": 10, "tfidf_predictions": 10, "transformer_predictions": 10}
        self.assertEqual(p.readiness_blockers([row]), [])
        self.assertTrue(p.readiness_blockers([row | {"transformer_predictions": 9}]))
        self.assertTrue(p.readiness_blockers([row | {"judged_pairs": 9, "tfidf_predictions": 9, "transformer_predictions": 9}]))
        self.assertTrue(p.readiness_blockers([]))

    def test_zero_is_valid_but_blank_or_out_of_range_is_not(self):
        judged, _ = p.join_judged(table([self.row]), table([self.row]), table([self.pred]))
        self.assertEqual(judged[("c1", "j1")]["human_relevance"], "0")
        for bad in ("", "-1", "4", "2.5", "nan"):
            with self.subTest(bad=bad), self.assertRaises(v.ValidationError):
                p.join_judged(table([self.row]), table([self.row | {"human_relevance": bad}]), table([self.pred]))

    def test_missing_and_extra_keys_all_reported(self):
        expected = table([self.row, self.row | {"candidate_id": "c2"}])
        extra = table([self.row | {"candidate_id": "extra"}])
        with self.assertRaises(v.ValidationError) as caught:
            p.join_judged(expected, extra, table([self.pred]))
        for key in ("c1", "c2", "extra"):
            self.assertIn(key, str(caught.exception))

    def test_duplicate_prediction_fails_join(self):
        with self.assertRaisesRegex(v.ValidationError, "duplicate pair"):
            p.join_judged(table([self.row]), table([self.row]), table([self.pred, self.pred]))

    def test_structural_unknown_pairs_are_reported_without_truncation(self):
        rows = [self.row | {"candidate_id": f"unknown{i}"} for i in range(8)]
        with self.assertRaises(v.ValidationError) as caught:
            v.compare_to_source(table(rows), {})
        for i in range(8):
            self.assertIn(f"unknown{i}", str(caught.exception))

    def test_missing_model_score_and_text_drift_fail(self):
        for changes in ({"tfidf_score": ""}, {"transformer_score": "nan"}, {"resume_text": "changed"}):
            with self.subTest(changes=changes), self.assertRaises(v.ValidationError):
                p.join_judged(table([self.row]), table([self.row]), table([self.pred | changes]))

    def test_missing_prediction_key_fails(self):
        with self.assertRaisesRegex(v.ValidationError, "missing judged pairs.*c1"):
            p.join_judged(table([self.row]), table([self.row]), table([self.pred | {"candidate_id": "c9"}]))

    def test_borderline_flag_retains_label_and_unresolved_status(self):
        row = annotation("3", "High relevance (Borderline 2/3): matches 2/3 required skills (python, sql); missing flask.")
        before = dict(row)
        flags = p.inspect_note(row, {})
        self.assertEqual([f["concern"] for f in flags], ["explicit_uncertainty"])
        self.assertEqual(row, before)
        self.assertEqual(flags[0]["original_relevance"], "3")
        self.assertEqual(flags[0]["resolution"], "")

    def test_note_category_and_unsupported_skill_flags(self):
        flags = p.inspect_note(annotation("2", "High relevance: covers 1/3 required skills (rust); missing sql."), {})
        kinds = {f["concern"] for f in flags}
        self.assertEqual(kinds, {"label_note_mismatch", "skill_evidence_not_found", "missing_skill_mentioned"})
        self.assertFalse(p.contains_term("swiftui react-native", "swift"))
        self.assertFalse(p.contains_term("swiftui react-native", "react"))

    def test_legacy_overlap_is_not_subtracted_or_adjudicated(self):
        flags = p.inspect_note(annotation("3", "High relevance: covers 2/3 required skills (python, sql); missing flask."),
                               {"relevance_rating": "2", "rating_reason": "old reason"})
        self.assertEqual(flags[0]["concern"], "legacy_scale_unreconciled")
        self.assertEqual(flags[0]["original_relevance"], "3")
        self.assertEqual(flags[0]["legacy_relevance"], "2")
        self.assertEqual(flags[0]["review_status"], "unresolved")

    def test_review_log_edits_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "results").mkdir()
            target = root / "results" / "annotation_review_log.csv"
            target.write_text("researcher edits", encoding="utf-8")
            with self.assertRaisesRegex(v.ValidationError, "preserve reviewer edits"):
                p.publish_pooled(root, {"annotation_review_log.csv": "new"}, {})
            self.assertEqual(target.read_text(), "researcher edits")

    def test_changed_workbook_requires_new_approval(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "results").mkdir()
            (root / p.DECISIONS).write_bytes((ROOT / p.DECISIONS).read_bytes())
            (root / v.INPUTS["completed"]).write_bytes(b"different workbook")
            with self.assertRaisesRegex(v.ValidationError, "approved snapshot"):
                p.build_pooled(root)


class ApprovedSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.before = {path: v.sha256(ROOT / path) for path in v.INPUTS.values()}
        cls.artifacts, cls.summary = p.build_pooled(ROOT)

    def test_exact_approved_labels_and_equal_model_coverage(self):
        rows = list(csv.DictReader(io.StringIO(self.artifacts["pooled_evaluation_dataset.csv"])))
        source = v.index_pairs(v.read_annotation_xlsx(ROOT / v.INPUTS["completed"]))
        self.assertEqual(len(rows), 197)
        self.assertEqual(set(v.pair(r) for r in rows), set(source))
        for row in rows:
            self.assertEqual(row["human_relevance"], source[v.pair(row)]["human_relevance"])
            self.assertEqual(row["original_relevance"], row["human_relevance"])
            self.assertTrue(row["tfidf_score"] and row["transformer_score"])
        self.assertEqual(self.summary["label_counts"], {"1": 6, "2": 62, "3": 129})
        self.assertEqual(self.summary["jobs_sufficient_for_k10"], 12)

    def test_every_exclusion_is_identified_and_no_zero_imputed(self):
        excluded = list(csv.DictReader(io.StringIO(self.artifacts["excluded_unjudged_pairs.csv"])))
        self.assertEqual(len(excluded), 763)
        self.assertTrue(all("no relevance inferred" in r["reason"] for r in excluded))
        self.assertNotIn("human_relevance", excluded[0])

    def test_approval_does_not_imply_research_alignment_or_no_concerns(self):
        self.assertTrue(self.summary["phase_1_complete"])
        self.assertEqual(self.summary["phase_2_readiness"], "READY")
        self.assertEqual(self.summary["research_document_alignment"], "Pending verification")
        self.assertFalse(self.summary["phase_2_execution_authorized"])
        self.assertGreater(self.summary["concern_counts"]["explicit_uncertainty"], 0)
        self.assertEqual(self.summary["concern_counts"]["legacy_scale_unreconciled"], 9)

    def test_deterministic_and_inputs_preserved(self):
        artifacts, summary = p.build_pooled(ROOT)
        self.assertEqual(artifacts, self.artifacts)
        self.assertEqual(summary, self.summary)
        self.assertEqual(self.before, {path: v.sha256(ROOT / path) for path in v.INPUTS.values()})

    def test_all_hashes_match_and_publication_is_idempotent(self):
        for path, digest in self.summary["inputs_sha256"].items():
            self.assertEqual(v.sha256(ROOT / path), digest)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            artifacts = {"annotation_review_log.csv": "candidate_id,job_id\n"}
            summary = {"inputs_sha256": {}, "phase_1_complete": True, "phase_2_readiness": "READY"}
            run = p.publish_pooled(root, artifacts, summary)
            self.assertEqual(run, p.publish_pooled(root, artifacts, summary))
            self.assertEqual((run / "annotation_review_log.csv").read_bytes(),
                             (root / "results/annotation_review_log.csv").read_bytes())
            manifest = json.loads((run / "manifest.json").read_text())
            self.assertTrue(manifest["phase_1_complete"])
            self.assertEqual(manifest["phase_2_readiness"], "READY")
            self.assertFalse(manifest["phase_2_execution_authorized"])


if __name__ == "__main__":
    unittest.main()
