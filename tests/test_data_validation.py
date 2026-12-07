"""Run with: <python> -B -m unittest discover -s tests -v"""

from __future__ import annotations

import csv
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from fairmatch.data_validation import (  # noqa: E402
    ANNOTATION_COLUMNS, INPUTS, NS, RAW_COLUMNS, REL_NS, SHEET_NAME, Table,
    ValidationError, build_review, compare_to_source, index_pairs, number,
    read_annotation_xlsx, read_csv, sha256, table_from_rows, validate_dataset,
    validate_predictions, validate_ratings, write_review,
)


def source_rows() -> list[dict[str, str]]:
    return [dict(zip(RAW_COLUMNS, [candidate, "job1", group, category,
                                  "python experience", "python job", "2", "2"]))
            for candidate, group, category in [("c1", "1", "A"), ("c2", "0", "C")]]


def predicted_rows() -> list[dict[str, str]]:
    return [row | {"tfidf_score": str(score), "transformer_score": str(score),
                   "tfidf_rank": str(rank), "transformer_rank": str(rank),
                   "fairness_aware_rank": str(rank), "fairness_selected": "1",
                   "skill_coverage": "0.5", "proxy_relevance": "1"}
            for row, score, rank in zip(source_rows(), [0.8, 0.4], [1, 2])]


def table(rows: list[dict[str, str]]) -> Table:
    return Table("fixture", list(rows[0]), rows, [])


def workbook_fixture(path: Path, *, formula: bool = False, shared: bool = False) -> None:
    """Minimal OOXML fixture exercising sparse cells and both string encodings."""
    namespace = NS["s"]
    header = "".join(f'<c r="{chr(65+i)}1" t="inlineStr"><is><t>{name}</t></is></c>'
                     for i, name in enumerate(ANNOTATION_COLUMNS))
    id_cell = '<c r="A2" t="s"><v>0</v></c>' if shared else '<c r="A2" t="inlineStr"><is><t>c1</t></is></c>'
    label = '<c r="E2"><f>1+1</f><v>2</v></c>' if formula else '<c r="E2"><v>2</v></c>'
    with ZipFile(path, "w") as archive:
        archive.writestr("xl/workbook.xml", f'<workbook xmlns="{namespace}" xmlns:r="{REL_NS}"><sheets><sheet name="{SHEET_NAME}" sheetId="1" r:id="rId1"/></sheets></workbook>')
        archive.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
        archive.writestr("xl/worksheets/sheet1.xml", f'<worksheet xmlns="{namespace}"><sheetData><row r="1">{header}</row><row r="2">{id_cell}<c r="B2" t="inlineStr"><is><t>job1</t></is></c>{label}</row></sheetData></worksheet>')
        if shared:
            archive.writestr("xl/sharedStrings.xml", f'<sst xmlns="{namespace}"><si><t>c1</t></si></sst>')


class InputValidationTests(unittest.TestCase):
    def test_duplicate_pair_is_rejected(self):
        rows = source_rows()
        with self.assertRaisesRegex(ValidationError, "duplicate pair"):
            index_pairs(table(rows + [rows[0]]))

    def test_padded_identifier_is_not_silently_normalized(self):
        rows = source_rows()
        rows[0]["candidate_id"] = " c1"
        with self.assertRaisesRegex(ValidationError, "whitespace-padded"):
            index_pairs(table(rows))

    def test_unknown_pair_and_text_mismatch_are_rejected(self):
        source = validate_dataset(table(source_rows()))
        for field, value, message in [("candidate_id", "unknown", "unmatched"),
                                      ("resume_text", "different text", "differs")]:
            with self.subTest(field=field):
                rows = source_rows()
                rows[0][field] = value
                with self.assertRaisesRegex(ValidationError, message):
                    compare_to_source(table(rows), source)

    def test_missing_full_population_is_rejected(self):
        with self.assertRaisesRegex(ValidationError, "incomplete source key"):
            compare_to_source(table(source_rows()[:1]), index_pairs(table(source_rows())), exact_keys=True)

    def test_dataset_word_count_and_category_contract(self):
        for column, value in [("resume_wc", "99"), ("school_category", "Z"), ("is_top_school", "0")]:
            with self.subTest(column=column):
                rows = source_rows()
                rows[0][column] = value
                with self.assertRaises(ValidationError):
                    validate_dataset(table(rows))

    def test_nonfinite_and_fractional_integers_are_rejected(self):
        for value in ["nan", "inf", "-inf", "", "unknown"]:
            with self.subTest(value=value), self.assertRaises(ValidationError):
                number(value, "test")
        for value in ["1.5", "1.0"]:
            with self.subTest(value=value), self.assertRaises(ValidationError):
                number(value, "test", integer=True)

    def test_rank_permutation_score_direction_and_flag(self):
        source = validate_dataset(table(source_rows()))
        self.assertEqual(len(validate_predictions(table(predicted_rows()), source)), 2)
        for column, value in [("tfidf_rank", "2"), ("tfidf_score", "0.1"),
                              ("fairness_selected", "0"), ("transformer_score", "nan")]:
            with self.subTest(column=column):
                rows = predicted_rows()
                rows[0][column] = value
                with self.assertRaises(ValidationError):
                    validate_predictions(table(rows), source)

    def test_missing_label_is_not_a_zero(self):
        rows = [{"candidate_id": "c1", "job_id": "j1", "human_relevance": ""}]
        validate_ratings(table(rows), "human_relevance", {"1", "2", "3"}, allow_blank=True)
        self.assertEqual(rows[0]["human_relevance"], "")
        with self.assertRaises(ValidationError):
            validate_ratings(table(rows), "human_relevance", {"1", "2", "3"}, allow_blank=False)

    def test_header_repairs_preserve_unnamed_values(self):
        parsed = table_from_rows("fixture", [["  ", "job_id", ""], ["c1", "j1", "review note"]],
                                 repair_candidate_header=True)
        self.assertEqual(parsed.columns, ["candidate_id", "job_id", "_unnamed_3"])
        self.assertEqual(parsed.rows[0]["_unnamed_3"], "review note")
        self.assertEqual(len(parsed.header_changes), 2)

    def test_duplicate_header_and_bad_row_width_are_rejected(self):
        for records in [[["a", "a"], ["1", "2"]], [["a", "b"], ["1"]], []]:
            with self.subTest(records=records), self.assertRaises(ValidationError):
                table_from_rows("fixture", records)

    def test_csv_quoted_multiline_text_and_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.csv"
            for newline in ("\n", "\r\n"):
                with self.subTest(newline=repr(newline)):
                    text = f"Python, SQL{newline}Second line"
                    content = f'\ufeffcandidate_id,job_id,resume_text{newline}c1,j1,"{text}"{newline}'
                    path.write_bytes(content.encode("utf-8"))
                    parsed = read_csv(path)
                    self.assertEqual(parsed.rows[0]["resume_text"], text)

    def test_xlsx_sparse_inline_and_shared_strings(self):
        with tempfile.TemporaryDirectory() as directory:
            for shared in (True, False):
                with self.subTest(shared=shared):
                    path = Path(directory) / "fixture.xlsx"
                    workbook_fixture(path, shared=shared)
                    row = read_annotation_xlsx(path).rows[0]
                    self.assertEqual((row["candidate_id"], row["human_relevance"], row["annotation_notes"]),
                                     ("c1", "2", ""))

    def test_xlsx_formula_cache_is_never_used_as_label(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.xlsx"
            workbook_fixture(path, formula=True)
            with self.assertRaisesRegex(ValidationError, "formulas"):
                read_annotation_xlsx(path)

    def test_run_is_idempotent_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            summary = {"inputs_sha256": {}}
            output = write_review(root, {"review.csv": "a\n1\n"}, summary)
            self.assertEqual(write_review(root, {"review.csv": "a\n1\n"}, summary), output)
            (output / "review.csv").write_text("edited", encoding="utf-8")
            with self.assertRaisesRegex(ValidationError, "refusing overwrite"):
                write_review(root, {"review.csv": "a\n1\n"}, summary)
            self.assertEqual((output / "review.csv").read_text(), "edited")

    def test_changed_input_prevents_publication(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "input.csv").write_text("new", encoding="utf-8")
            with self.assertRaisesRegex(ValidationError, "input changed"):
                write_review(root, {}, {"inputs_sha256": {"input.csv": "old-digest"}})
            self.assertFalse((root / "results").exists())


class CurrentDatasetRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.before = {path: sha256(ROOT / path) for path in INPUTS.values()}
        cls.artifacts, cls.summary = build_review(ROOT)

    def test_audited_key_counts_and_coverage(self):
        self.assertEqual(self.summary["counts"]["dataset"], 960)
        self.assertEqual(self.summary["counts"]["completed"], 197)
        self.assertEqual(self.summary["overlapping_ratings"], 9)
        self.assertEqual(self.summary["conditional_disagreements"], 3)
        self.assertEqual(self.summary["missing_fairness_top10_judgments"], 15)
        rows = list(csv.DictReader(io.StringIO(self.artifacts["top10_judgment_coverage.csv"])))
        for method in ("TF-IDF", "Transformer"):
            self.assertEqual(sum(int(r["labels_missing"]) for r in rows if r["method"] == method), 0)

    def test_labels_are_preserved_but_not_promoted_to_ground_truth(self):
        rows = list(csv.DictReader(io.StringIO(self.artifacts["annotation_join_report.csv"])))
        self.assertEqual({r["raw_label"] for r in rows}, {"1", "2", "3"})
        self.assertTrue(all(r["evaluation_relevance"] == "" and r["evaluation_ready"] == "false" for r in rows))
        missing = list(csv.DictReader(io.StringIO(self.artifacts["missing_fairness_annotations.csv"])))
        self.assertTrue(all(not r["human_relevance"] and not r["annotation_notes"] for r in missing))
        self.assertIn(("C000653", "job008"), {(r["candidate_id"], r["job_id"]) for r in missing})

    def test_previously_hidden_metadata_is_preserved(self):
        cells = self.summary["unnamed_populated_cells"]
        self.assertEqual(len(cells), 1)
        self.assertEqual((cells[0]["candidate_id"], cells[0]["column"], cells[0]["value"]),
                         ("C000033", "_unnamed_11", "requirements"))

    def test_validation_does_not_change_any_input(self):
        self.assertEqual(self.before, {path: sha256(ROOT / path) for path in INPUTS.values()})

    def test_repeat_analysis_is_deterministic(self):
        repeated, summary = build_review(ROOT)
        self.assertEqual(repeated, self.artifacts)
        self.assertEqual(summary, self.summary)

    def test_required_annotation_text_column_cannot_be_silently_skipped(self):
        def missing_text(path, **kwargs):
            parsed = read_csv(path, **kwargs)
            if path.name == "fairmatch_human_annotation_sheet.csv":
                parsed.columns.remove("job_text")
                for row in parsed.rows:
                    del row["job_text"]
            return parsed

        with patch("fairmatch.data_validation.read_csv", side_effect=missing_text):
            with self.assertRaisesRegex(ValidationError, "missing columns.*job_text"):
                build_review(ROOT)


if __name__ == "__main__":
    unittest.main()
