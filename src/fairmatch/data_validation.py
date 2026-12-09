"""Read-only input checks and versioned Phase 1 review artifacts.

Uses only the standard library. No label conversion, annotation adjudication,
model inference, or ranking evaluation is performed. XLSX support is deliberately
limited to the plain, formula-free annotation table used by this project.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import platform
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from zipfile import BadZipFile, ZipFile


class ValidationError(ValueError):
    """An input cannot safely be included in the structural review dataset."""


@dataclass
class Table:
    name: str
    columns: list[str]
    rows: list[dict[str, str]]
    header_changes: list[dict[str, str]]


KEY = ("candidate_id", "job_id")
RAW_COLUMNS = (*KEY, "is_top_school", "school_category", "resume_text",
               "job_text", "resume_wc", "job_wc")
RANK_COLUMNS = ("tfidf_rank", "transformer_rank", "fairness_aware_rank")
SCORE_COLUMNS = ("tfidf_score", "transformer_score")
ANNOTATION_COLUMNS = (*KEY, "resume_text", "job_text", "human_relevance",
                      "annotation_notes")
INPUTS = {
    "dataset": "data/pairs_longtext.csv",
    "predictions": "results/fairmatch_ranked_results.csv",
    "scores": "results/model_score_comparison.csv",
    "legacy": "results/fairmatch_human_relevance_template.csv",
    "full_sheet": "results/fairmatch_human_annotation_sheet.csv",
    "pool": "results/fairmatch_pooled_annotation.csv",
    "completed": "results/fairmatch_pooled_annotation_completed.xlsx",
    "sample": "notebooks/fairmatch_annotation_template.csv",
}
SHEET_NAME = "fairmatch_pooled_annotation"
NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def table_from_rows(name: str, records: list[list[str]], *,
                    repair_candidate_header: bool = False) -> Table:
    require(bool(records), f"{name}: empty table")
    original = records[0]
    columns = []
    changes = []
    for i, header in enumerate(original):
        fixed = header
        if not header.strip():
            fixed = "candidate_id" if repair_candidate_header and i == 0 else f"_unnamed_{i + 1}"
        require(fixed not in columns, f"{name}: duplicate header {fixed!r}")
        columns.append(fixed)
        if fixed != header:
            changes.append({"column": str(i + 1), "original": header, "derived": fixed})
    rows = []
    for row_number, values in enumerate(records[1:], 2):
        if not any(value.strip() for value in values):
            continue
        require(len(values) == len(columns),
                f"{name}: row {row_number} has {len(values)} fields, expected {len(columns)}")
        rows.append(dict(zip(columns, values)))
    require(bool(rows), f"{name}: no data rows")
    return Table(name, columns, rows, changes)


def read_csv(path: Path, *, repair_candidate_header: bool = False) -> Table:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return table_from_rows(path.name, list(csv.reader(stream, strict=True)),
                               repair_candidate_header=repair_candidate_header)


def read_annotation_xlsx(path: Path) -> Table:
    """Read the named annotation worksheet; never evaluate formula/cache values."""
    with ZipFile(path) as archive:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        sheets = workbook.findall("s:sheets/s:sheet", NS)
        require(len(sheets) == 1 and sheets[0].get("name") == SHEET_NAME,
                f"{path.name}: expected the single worksheet {SHEET_NAME!r}")
        relationships = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        relation_id = sheets[0].get(f"{{{REL_NS}}}id")
        relation = next((r for r in relationships if r.get("Id") == relation_id), None)
        require(relation is not None, f"{path.name}: missing worksheet relationship")
        assert relation is not None
        require(relation.get("TargetMode") != "External", "External worksheet is unsupported")
        target = relation.get("Target", "")
        part = posixpath.normpath(target.lstrip("/") if target.startswith("/")
                                 else posixpath.join("xl", target))
        require(part.startswith("xl/"), "Worksheet target must stay inside xl/")
        shared = []
        if "xl/sharedStrings.xml" in archive.namelist():
            strings = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = ["".join(node.itertext()) for node in strings.findall("s:si", NS)]
        sheet = ET.fromstring(archive.read(part))
        require(not sheet.findall(".//s:f", NS), f"{path.name}: annotation formulas are unsupported")
        require(not sheet.findall("s:mergeCells/s:mergeCell", NS),
                f"{path.name}: merged annotation cells are unsupported")
        records = []
        for row in sheet.findall("s:sheetData/s:row", NS):
            values = [""] * len(ANNOTATION_COLUMNS)
            seen = set()
            for cell in row.findall("s:c", NS):
                address = cell.get("r", "")
                match = re.fullmatch(r"([A-Z]+)[1-9][0-9]*", address)
                require(match is not None, f"Invalid cell address: {address}")
                assert match is not None
                column = 0
                for letter in match[1]:
                    column = column * 26 + ord(letter) - ord("A") + 1
                require(column not in seen, f"Duplicate cell column: {address}")
                seen.add(column)
                kind = cell.get("t", "n")
                value = cell.findtext("s:v", default="", namespaces=NS)
                if kind == "s":
                    require(value.isdigit() and int(value) < len(shared),
                            f"Invalid shared-string index: {address}")
                    value = shared[int(value)]
                elif kind == "inlineStr":
                    inline = cell.find("s:is", NS)
                    value = "" if inline is None else "".join(inline.itertext())
                else:
                    require(kind in {"n", "str"}, f"Unsupported cell type {kind}: {address}")
                if column > len(values):
                    require(not value, f"Unexpected populated column: {address}")
                else:
                    values[column - 1] = value
            records.append(values)
    table = table_from_rows(path.name, records)
    require(tuple(table.columns) == ANNOTATION_COLUMNS, f"{path.name}: unexpected annotation schema")
    return table


def require_columns(table: Table, columns: tuple[str, ...]) -> None:
    require(set(columns) <= set(table.columns),
            f"{table.name}: missing columns {sorted(set(columns) - set(table.columns))}")


def pair(row: dict[str, str]) -> tuple[str, str]:
    return row[KEY[0]], row[KEY[1]]


def index_pairs(table: Table) -> dict[tuple[str, str], dict[str, str]]:
    require_columns(table, KEY)
    index = {}
    for row in table.rows:
        key = pair(row)
        require(all(value and value == value.strip() for value in key),
                f"{table.name}: blank or whitespace-padded key {key}")
        require(key not in index, f"{table.name}: duplicate pair {key}")
        index[key] = row
    return index


def number(value: str, context: str, *, integer: bool = False) -> float:
    try:
        result = float(value)
    except ValueError as exc:
        raise ValidationError(f"{context}: not numeric: {value!r}") from exc
    require(math.isfinite(result), f"{context}: nonfinite number")
    require(not integer or (result.is_integer() and re.fullmatch(r"[+-]?\d+", value) is not None),
            f"{context}: expected an integer string")
    return result


def validate_dataset(table: Table) -> dict[tuple[str, str], dict[str, str]]:
    require_columns(table, RAW_COLUMNS)
    index = index_pairs(table)
    job_texts: dict[str, str] = {}
    for key, row in index.items():
        require(all(row[c].strip() for c in RAW_COLUMNS), f"{key}: blank source field")
        require(row["school_category"] in {"A", "B", "C", "D"}, f"{key}: unknown school category")
        expected = "1" if row["school_category"] == "A" else "0"
        require(row["is_top_school"] == expected, f"{key}: school mapping violates current data contract")
        for prefix in ("resume", "job"):
            wc = number(row[f"{prefix}_wc"], f"{key}: {prefix}_wc", integer=True)
            require(wc == len(row[f"{prefix}_text"].split()), f"{key}: incorrect {prefix} word count")
        job = row["job_id"]
        require(job not in job_texts or job_texts[job] == row["job_text"], f"{job}: inconsistent job text")
        job_texts[job] = row["job_text"]
    return index


def compare_to_source(table: Table, source: dict, *, exact_keys: bool = False) -> dict:
    index = index_pairs(table)
    missing = set(index) - set(source)
    require(not missing, f"{table.name}: unmatched keys {sorted(missing)}")
    require(not exact_keys or set(index) == set(source),
            f"{table.name}: incomplete source key coverage; missing={sorted(set(source) - set(index))}")
    for key, row in index.items():
        for column in RAW_COLUMNS:
            if column in table.columns:
                require(row[column] == source[key][column], f"{table.name}: {key} differs in {column}")
    return index


def validate_predictions(table: Table, source: dict) -> dict:
    require_columns(table, (*RAW_COLUMNS, *SCORE_COLUMNS, *RANK_COLUMNS,
                            "fairness_selected", "skill_coverage", "proxy_relevance"))
    index = compare_to_source(table, source, exact_keys=True)
    jobs: dict[str, list[dict[str, str]]] = defaultdict(list)
    for key, row in index.items():
        for column, low, high in (("tfidf_score", 0, 1), ("transformer_score", -1, 1),
                                  ("skill_coverage", 0, 1)):
            require(low <= number(row[column], f"{key}: {column}") <= high, f"{key}: {column} out of range")
        require(row["proxy_relevance"] in {"0", "1", "2"}, f"{key}: invalid proxy label")
        for column in RANK_COLUMNS:
            number(row[column], f"{key}: {column}", integer=True)
        expected = "1" if int(row["fairness_aware_rank"]) <= 10 else "0"
        require(row["fairness_selected"] == expected, f"{key}: selection flag/rank mismatch")
        jobs[row["job_id"]].append(row)
    for job, rows in jobs.items():
        for column in RANK_COLUMNS:
            require(sorted(int(r[column]) for r in rows) == list(range(1, len(rows) + 1)),
                    f"{job}: {column} is not a complete permutation")
        for score, rank_column in zip(SCORE_COLUMNS, RANK_COLUMNS[:2]):
            ordered = sorted(rows, key=lambda r: int(r[rank_column]))
            require(all(float(a[score]) >= float(b[score]) for a, b in zip(ordered, ordered[1:])),
                    f"{job}: {rank_column} contradicts descending scores")
    return index


def validate_ratings(table: Table, column: str, allowed: set[str], *, allow_blank: bool) -> None:
    require_columns(table, (column,))
    for row in table.rows:
        value = row[column]
        require(value in allowed or (allow_blank and value == ""),
                f"{table.name}: {pair(row)} invalid {column}={value!r}")


def csv_text(rows: list[dict], columns: list[str]) -> str:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_review(root: Path) -> tuple[dict[str, str], dict]:
    """Validate source artifacts and return proposed outputs entirely in memory."""
    paths = {name: root / relative for name, relative in INPUTS.items()}
    hashes = {INPUTS[name]: sha256(path) for name, path in paths.items()}
    tables = {name: read_csv(path, repair_candidate_header=name == "sample")
              for name, path in paths.items() if name != "completed"}
    tables["completed"] = read_annotation_xlsx(paths["completed"])
    for name in ("pool", "full_sheet", "completed"):
        require_columns(tables[name], ANNOTATION_COLUMNS)
    require_columns(tables["sample"], (*KEY, "resume_text", "job_text", "skill_coverage",
                                       "proxy_relevance", "human_relevance"))
    require_columns(tables["legacy"], (*KEY, "resume_text", "job_text", *SCORE_COLUMNS,
                                       "transformer_rank", "fairness_aware_rank",
                                       "relevance_rating", "rating_reason"))
    source = validate_dataset(tables["dataset"])
    predictions = validate_predictions(tables["predictions"], source)
    indexes = {name: compare_to_source(table, source, exact_keys=name in {"scores", "legacy", "full_sheet"})
               for name, table in tables.items() if name not in {"dataset", "predictions"}}
    pool, completed, legacy = (indexes[name] for name in ("pool", "completed", "legacy"))
    require(set(pool) == set(completed),
            "Completed workbook does not exactly cover the original pool; "
            f"missing={sorted(set(pool) - set(completed))}; extra={sorted(set(completed) - set(pool))}")
    expected_pool = {key for key, row in predictions.items()
                     if int(row["tfidf_rank"]) <= 10 or int(row["transformer_rank"]) <= 10}
    require(set(pool) == expected_pool, "Pool differs from saved TF-IDF/transformer top-10 union; "
            f"missing={sorted(expected_pool - set(pool))}; extra={sorted(set(pool) - expected_pool)}")
    for name in ("pool", "full_sheet", "sample"):
        validate_ratings(tables[name], "human_relevance", {"0", "1", "2", "3"}, allow_blank=True)
    validate_ratings(tables["completed"], "human_relevance", {"0", "1", "2", "3"}, allow_blank=False)
    validate_ratings(tables["legacy"], "relevance_rating", {"0", "1", "2"}, allow_blank=True)
    require(all(r["annotation_notes"].strip() for r in completed.values()), "Completed annotation notes are missing")
    score_deltas = {}
    for name in ("scores", "legacy"):
        require_columns(tables[name], SCORE_COLUMNS)
        for column in SCORE_COLUMNS:
            differences = [abs(number(r[column], f"{name}: {key}: {column}") - float(predictions[key][column]))
                           for key, r in indexes[name].items()]
            score_deltas[f"{name}.{column}"] = max(differences)
            require(max(differences) <= 1e-7, f"{name}: material {column} mismatch")
        for column in RANK_COLUMNS:
            if column in tables[name].columns:
                require(all(r[column] == predictions[k][column] for k, r in indexes[name].items()),
                        f"{name}: {column} mismatch")
    review_rows = []
    overlap_rows = []
    for key in sorted(completed):
        row, pred = completed[key], predictions[key]
        old = legacy[key]["relevance_rating"]
        status = "no_legacy_rating"
        if old:
            # Diagnostic hypothesis only: never becomes an accepted evaluation label.
            status = "conditional_agreement" if int(old) == int(row["human_relevance"]) - 1 else "needs_adjudication"
            overlap_rows.append({"candidate_id": key[0], "job_id": key[1],
                                 "legacy_rating_raw": old, "completed_rating_raw": row["human_relevance"],
                                 "comparison_assumption": "workbook_minus_one_NOT_APPROVED",
                                 "review_status": status, "legacy_reason": legacy[key]["rating_reason"],
                                 "completed_note": row["annotation_notes"]})
        review_rows.append({"candidate_id": key[0], "job_id": key[1],
                            "annotation_source": INPUTS["completed"], "annotation_sheet": SHEET_NAME,
                            "raw_label": row["human_relevance"], "raw_note": row["annotation_notes"],
                            "legacy_label_raw": old, "legacy_review_status": status,
                            "provenance_status": "unverified", "rubric_status": "unconfirmed",
                            "evaluation_relevance": "", "evaluation_ready": "false",
                            **{c: pred[c] for c in (*SCORE_COLUMNS, *RANK_COLUMNS)}})
    coverage = []
    missing_rows = []
    for job in sorted({r["job_id"] for r in predictions.values()}):
        job_rows = [r for r in predictions.values() if r["job_id"] == job]
        for method, column in zip(("TF-IDF", "Transformer", "Fairness-aware-exported"), RANK_COLUMNS):
            selected = sorted(job_rows, key=lambda r: int(r[column]))[:10]
            unjudged = [r for r in selected if pair(r) not in completed]
            coverage.append({"job_id": job, "method": method, "cutoff": 10,
                             "retrieved": len(selected), "labels_present": len(selected) - len(unjudged),
                             "labels_missing": len(unjudged), "approved_labels": 0})
            if column == "fairness_aware_rank":
                for row in unjudged:
                    missing_rows.append({c: row[c] for c in ANNOTATION_COLUMNS[:4]} |
                                        {"human_relevance": "", "annotation_notes": ""})
    unnamed = [{"source": INPUTS[name], "candidate_id": row["candidate_id"], "job_id": row["job_id"],
                "column": column, "value": row[column]}
               for name, table in tables.items() for row in table.rows for column in table.columns
               if column.startswith("_unnamed_") and row[column]]
    summary = {
        "structural_validation": "passed", "phase_1_complete": False, "evaluation_ready": False,
        "counts": {name: len(table.rows) for name, table in tables.items()},
        "jobs": dict(sorted(Counter(r["job_id"] for r in source.values()).items())),
        "school_category": dict(sorted(Counter(r["school_category"] for r in source.values()).items())),
        "completed_raw_labels": dict(sorted(Counter(r["human_relevance"] for r in completed.values()).items())),
        "legacy_labels_present": sum(bool(r["relevance_rating"]) for r in legacy.values()),
        "overlapping_ratings": len(overlap_rows),
        "conditional_disagreements": sum(r["review_status"] == "needs_adjudication" for r in overlap_rows),
        "missing_fairness_top10_judgments": len(missing_rows),
        "score_max_absolute_differences": score_deltas,
        "derived_header_repairs": {INPUTS[n]: t.header_changes for n, t in tables.items() if t.header_changes},
        "unnamed_populated_cells": unnamed,
        "pending_decisions": ["Research documents and scope reconciliation", "Dataset source and category definitions",
                              "Annotation authorship, AI assistance and independent review", "Rubric and label-scale approval",
                              "Adjudication of overlapping ratings", "Judgment coverage and metric universe"],
        "inputs_sha256": hashes,
    }
    artifacts = {
        "validation_summary.json": json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        "annotation_join_report.csv": csv_text(review_rows, list(review_rows[0])),
        "rating_overlap_review.csv": csv_text(overlap_rows, [*KEY, "legacy_rating_raw", "completed_rating_raw",
            "comparison_assumption", "review_status", "legacy_reason", "completed_note"]),
        "top10_judgment_coverage.csv": csv_text(coverage, list(coverage[0])),
        "missing_fairness_annotations.csv": csv_text(missing_rows, list(ANNOTATION_COLUMNS)),
        "annotation_sample_header_repaired.csv": csv_text(tables["sample"].rows, tables["sample"].columns),
        "legacy_template_preserved_columns.csv": csv_text(tables["legacy"].rows, tables["legacy"].columns),
    }
    require(all(sha256(root / path) == digest for path, digest in hashes.items()),
            "An input changed during validation; discard this run and retry")
    return artifacts, summary


def write_review(root: Path, artifacts: dict[str, str], summary: dict) -> Path:
    """Create a content-addressed run; refuse changes to any existing run."""
    require(all(sha256(root / path) == digest for path, digest in summary["inputs_sha256"].items()),
            "An input changed before report publication; retry validation")
    source_digest = sha256(Path(__file__))
    output_hashes = {name: hashlib.sha256(value.encode("utf-8")).hexdigest()
                     for name, value in sorted(artifacts.items())}
    identity = json.dumps({"inputs": summary["inputs_sha256"], "validator": source_digest,
                           "pipeline": summary.get("pipeline_sha256", {}),
                           "outputs": output_hashes}, sort_keys=True)
    run_id = hashlib.sha256(identity.encode()).hexdigest()[:16]
    relative = Path("results") / "audit" / f"phase1_{run_id}"
    output = root / relative
    # Resolve before writing; a pre-existing symlink must not redirect reports elsewhere.
    require(output.resolve().is_relative_to((root / "results" / "audit").resolve()), "Unsafe output path")
    require((root / "results" / "audit").resolve().is_relative_to(root.resolve()), "Output escapes project")
    files = dict(artifacts)
    manifest = {"run_id": run_id, "validator_sha256": source_digest,
                "inputs_sha256": summary["inputs_sha256"], "python_version": platform.python_version(),
                "dependencies": "Python standard library only",
                "phase_1_complete": summary.get("phase_1_complete", False),
                "phase_2_readiness": summary.get("phase_2_readiness", "NOT ASSESSED"),
                "phase_2_execution_authorized": False,
                "pipeline_sha256": summary.get("pipeline_sha256", {}),
                "outputs_sha256": output_hashes}
    files["manifest.json"] = json.dumps(manifest, indent=2) + "\n"
    if output.exists():
        require({p.name for p in output.iterdir()} == set(files), "Existing run file inventory differs; refusing overwrite")
        for name, content in files.items():
            require((output / name).read_bytes() == content.encode("utf-8"),
                    f"Existing run differs at {name}; refusing overwrite")
        return output
    output.mkdir(parents=True, exist_ok=False)
    for name, content in files.items():
        with (output / name).open("x", encoding="utf-8", newline="") as stream:
            stream.write(content)
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--write-reports", action="store_true", help="Create a new immutable review run")
    args = parser.parse_args(argv)
    try:
        artifacts, summary = build_review(args.project_root.resolve())
        print(json.dumps({k: summary[k] for k in ("structural_validation", "phase_1_complete", "counts",
                                                "conditional_disagreements", "missing_fairness_top10_judgments")}, indent=2))
        if args.write_reports:
            print(f"Reports: {write_review(args.project_root.resolve(), artifacts, summary)}")
        print("Research readiness: PENDING. Raw labels preserved; no evaluation labels approved.")
        return 0
    except (ValidationError, OSError, csv.Error, ET.ParseError, KeyError, BadZipFile) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
