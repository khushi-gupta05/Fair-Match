"""Construct the approved Phase 1 judged pool; never compute ranking metrics."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import BadZipFile

if __package__:
    from . import data_validation as validation
else:  # Support the documented direct script invocation without installing a package.
    import data_validation as validation


DECISIONS = "docs/phase1_decisions.json"
REVIEW_COLUMNS = [*validation.KEY, "original_relevance", "review_status", "concern",
                  "evidence_or_reason", "resolution", "annotation_notes", "legacy_relevance"]
UNCERTAINTY = re.compile(r"\b(borderline|uncertain|ambiguous|unsure|needs review)\b", re.I)


def contains_term(text: str, term: str) -> bool:
    return re.search(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", text, re.I) is not None


def inspect_note(row: dict[str, str], legacy: dict[str, str]) -> list[dict[str, str]]:
    """Conservative screening of explicit notes; no semantic relabeling/adjudication."""
    note = row["annotation_notes"]
    concerns = []

    def flag(kind: str, evidence: str) -> None:
        concerns.append({**{k: row[k] for k in validation.KEY},
                         "original_relevance": row["human_relevance"],
                         "review_status": "unresolved", "concern": kind,
                         "evidence_or_reason": evidence, "resolution": "",
                         "annotation_notes": note, "legacy_relevance": legacy.get("relevance_rating", "")})

    if UNCERTAINTY.search(note):
        flag("explicit_uncertainty", "Original note explicitly marks uncertainty; label retained after owner's approval.")
    prefix = re.match(r"(Not relevant|Low relevance|Moderate relevance|High relevance)\b", note, re.I)
    categories = {"not relevant": "0", "low relevance": "1", "moderate relevance": "2", "high relevance": "3"}
    if prefix and categories[prefix[1].lower()] != row["human_relevance"]:
        flag("label_note_mismatch", "Note's verbal category disagrees with its stored numeric label.")
    claim = re.search(r"(\d+)/(\d+) required skills \(([^)]+)\)", note, re.I)
    if claim:
        listed = claim[3].split(";")[0]
        listed = re.sub(r"\s+in (production|toolkit only)$", "", listed, flags=re.I)
        terms = [t.strip() for t in listed.split(",")]
        if len(terms) != int(claim[1]):
            flag("skill_count_mismatch", f"Note claims {claim[1]} matched skills but lists {len(terms)}.")
        for term in terms:
            for field in ("resume_text", "job_text"):
                if not contains_term(row[field], term):
                    flag("skill_evidence_not_found", f"Literal skill {term!r} from note not found in {field}; synonyms/negation not assessed.")
    else:
        flag("skill_claim_not_screened", "Note lacks the recognized skill-list format; requires manual evidence review.")
    missing = re.search(r"; missing ([^.]+)\.", note, re.I)
    if missing:
        for term in (t.strip() for t in missing[1].split(",")):
            if contains_term(row["resume_text"], term):
                evidence = next(sentence.strip() for sentence in row["resume_text"].split(".")
                                if contains_term(sentence, term))
                flag("missing_skill_mentioned", f"Note calls {term!r} missing; resume says: {evidence!r}. "
                     "Literal mention may describe a general practice rather than the job-specific skill; contextual review needed.")
    if legacy.get("relevance_rating"):
        flag("legacy_scale_unreconciled",
             f"Legacy raw label {legacy['relevance_rating']} with reason {legacy['rating_reason']!r}; "
             "legacy 0-2 rubric not proven equivalent to approved 0-3. No subtraction or adjudication applied.")
    return concerns


def check_key_sets(expected: set, actual: set, context: str) -> None:
    validation.require(expected == actual,
                       f"{context}: missing={sorted(expected - actual)}; extra={sorted(actual - expected)}")


def join_judged(pool: validation.Table, completed: validation.Table,
                predictions: validation.Table) -> tuple[dict, dict]:
    """Strict one-to-one join; report every missing/extra pair before aborting."""
    expected = validation.index_pairs(pool)
    judged = validation.index_pairs(completed)
    predicted = validation.index_pairs(predictions)
    check_key_sets(set(expected), set(judged), "Completed pool")
    missing = set(judged) - set(predicted)
    validation.require(not missing, f"Predictions missing judged pairs: {sorted(missing)}")
    validation.validate_ratings(completed, "human_relevance", {"0", "1", "2", "3"}, allow_blank=False)
    for key, row in judged.items():
        for column in ("resume_text", "job_text"):
            validation.require(row[column] == expected[key][column] == predicted[key][column],
                               f"{key}: inconsistent {column}")
        for column, low in (("tfidf_score", 0), ("transformer_score", -1)):
            score = validation.number(predicted[key][column], f"{key}: {column}")
            validation.require(low <= score <= 1, f"{key}: invalid {column}")
    return judged, predicted


def inventory_results(root: Path, source: dict, predictions: dict) -> tuple[list[dict], dict]:
    """Inspect historical CSVs; metrics are inventoried, never re-evaluated."""
    inventory, hashes = [], {}
    for directory in ("results", "notebooks"):
        for path in sorted((root / directory).glob("*.csv")):
            if path.name == "annotation_review_log.csv":  # Derived output, not a new source.
                continue
            relative = path.relative_to(root).as_posix()
            hashes[relative] = validation.sha256(path)
            table = validation.read_csv(path, repair_candidate_header=path.name == "fairmatch_annotation_template.csv")
            score_columns = [c for c in validation.SCORE_COLUMNS if c in table.columns]
            if set(validation.KEY) <= set(table.columns):
                index = validation.compare_to_source(table, source)
                for key, row in index.items():
                    for column in score_columns:
                        delta = abs(validation.number(row[column], f"{relative}: {key}: {column}") - float(predictions[key][column]))
                        validation.require(delta <= 1e-7, f"{relative}: {key}: score mismatch")
                    for column in validation.RANK_COLUMNS:
                        if column in table.columns:
                            validation.require(row[column] == predictions[key][column], f"{relative}: {key}: rank mismatch")
                role = "pair artifact; scores/ranks checked where present"
            else:
                validation.require("job_id" in table.columns, f"Unrecognized result schema: {relative}")
                jobs = {r["job_id"] for r in source.values()}
                validation.require({r["job_id"] for r in table.rows} == jobs, f"{relative}: job coverage mismatch")
                key_columns = ["job_id"] + [c for c in ("method", "model") if c in table.columns]
                keys = [tuple(r[c] for c in key_columns) for r in table.rows]
                validation.require(len(keys) == len(set(keys)), f"{relative}: duplicate summary keys")
                for row in table.rows:
                    for column in table.columns:
                        if column not in key_columns:
                            validation.number(row[column], f"{relative}: {column}")
                role = "historical job summary; keys/numeric finiteness checked; not annotation-based predictions"
            inventory.append({"file": relative, "rows": len(table.rows), "columns": ";".join(table.columns),
                              "score_columns": ";".join(score_columns), "role": role})
    return inventory, hashes


def readiness_blockers(coverage: list[dict], cutoff: int = 10) -> list[str]:
    """Assess technical coverage after structural checks; documents are not a gate."""
    blockers = []
    if not coverage:
        blockers.append("No job pools available")
    for row in coverage:
        if row["judged_pairs"] < cutoff:
            blockers.append(f"{row['job_id']}: fewer than {cutoff} judged candidates")
        for model in ("tfidf", "transformer"):
            if row[f"{model}_predictions"] != row["judged_pairs"]:
                blockers.append(f"{row['job_id']}: incomplete {model} judged-pool coverage")
    return blockers


def build_pooled(root: Path) -> tuple[dict[str, str], dict]:
    decisions_path = root / DECISIONS
    decision_hash = validation.sha256(decisions_path)
    decisions = json.loads(decisions_path.read_text(encoding="utf-8"))
    validation.require(decisions.get("research_documents_required_for_development") is False,
                       "Expected the owner's approved technical-readiness workflow")
    validation.require(decisions["protocol_id"] == "fairmatch-pooled-v1" and
                       decisions["valid_labels"] == [0, 1, 2, 3] and
                       decisions["label_transformation"] == "identity" and
                       decisions["binary_relevance_threshold"] == 2 and
                       decisions["evaluation_universe"] == "judged_pool_per_job",
                       "Unsupported approved protocol; review implementation before changing methodology")
    validation.require(validation.sha256(root / validation.INPUTS["completed"]) == decisions["approved_workbook_sha256"],
                       "Workbook differs from researcher-approved snapshot; record renewed approval before publication")
    initial_hashes = {path: validation.sha256(root / path) for path in validation.INPUTS.values()}
    pipeline_hashes = {Path(__file__).name: validation.sha256(Path(__file__)),
                       Path(validation.__file__).name: validation.sha256(Path(validation.__file__))}
    completed = validation.read_annotation_xlsx(root / validation.INPUTS["completed"])
    judged, predictions = join_judged(validation.read_csv(root / validation.INPUTS["pool"]), completed,
                                     validation.read_csv(root / validation.INPUTS["predictions"]))
    # Reuse the existing complete structural checks; historical review outputs are not published here.
    _, structural = validation.build_review(root)
    validation.require(initial_hashes == structural["inputs_sha256"], "An input changed between join and structural validation")
    source = validation.validate_dataset(validation.read_csv(root / validation.INPUTS["dataset"]))
    legacy = validation.index_pairs(validation.read_csv(root / validation.INPUTS["legacy"]))
    inventory, extra_hashes = inventory_results(root, source, predictions)
    check_key_sets(set(source), set(predictions), "Full prediction universe")
    review, rows, coverage = [], [], []
    for key in sorted(judged, key=lambda k: (k[1], k[0])):
        row, pred = judged[key], predictions[key]
        concerns = inspect_note(row, legacy[key])
        review.extend(concerns)
        rows.append({**{c: row[c] for c in validation.ANNOTATION_COLUMNS},
                     "original_relevance": row["human_relevance"],
                     **{c: pred[c] for c in (*validation.SCORE_COLUMNS, "tfidf_rank", "transformer_rank")},
                     "annotation_provenance": decisions["annotation_provenance"],
                     "review_approval": "project_researcher_approved_per_owner_declaration",
                     "protocol_id": decisions["protocol_id"], "unresolved_concerns": len(concerns),
                     "concern_types": ";".join(sorted({c["concern"] for c in concerns}))})
    for job in sorted({r["job_id"] for r in source.values()}):
        job_rows = [r for r in rows if r["job_id"] == job]
        coverage.append({"job_id": job, "source_pairs": sum(r["job_id"] == job for r in source.values()),
                         "judged_pairs": len(job_rows), "tfidf_predictions": len(job_rows),
                         "transformer_predictions": len(job_rows),
                         "relevant_judged_pairs": sum(int(r["human_relevance"]) >= 2 for r in job_rows),
                         "has_at_least_10_judgments": str(len(job_rows) >= 10).lower(),
                         "flagged_pairs": sum(int(r["unresolved_concerns"]) > 0 for r in job_rows)})
    excluded = [{"candidate_id": key[0], "job_id": key[1], "reason": "outside_approved_judged_pool; no relevance inferred"}
                for key in sorted(set(source) - set(judged), key=lambda k: (k[1], k[0]))]
    hashes = {**structural["inputs_sha256"], **extra_hashes, DECISIONS: decision_hash}
    blockers = readiness_blockers(coverage)
    summary = {
        "protocol_id": decisions["protocol_id"], "structural_validation": "passed",
        "phase_1_complete": not blockers, "phase_2_readiness": "NOT READY" if blockers else "READY",
        "phase_2_execution_authorized": False,
        "technical_blockers": blockers,
        "readiness_reason": "; ".join(blockers) if blockers else
            "All technical Phase 1 checks passed for the approved two-model judged-pool comparison; await explicit Phase 2 approval",
        "pooled_dataset_constructed": True, "inputs_sha256": hashes, "pipeline_sha256": pipeline_hashes,
        "source_pairs": len(source), "source_jobs": len(coverage), "original_pool_pairs": len(judged),
        "completed_pairs": len(rows), "duplicate_pairs": 0, "missing_pool_pairs": 0, "extra_pool_pairs": 0,
        "missing_labels": 0, "invalid_labels": 0, "missing_notes": 0,
        "label_counts": dict(sorted(Counter(r["human_relevance"] for r in rows).items())),
        "tfidf_full_predictions": len(predictions), "transformer_full_predictions": len(predictions),
        "tfidf_judged_predictions": len(rows), "transformer_judged_predictions": len(rows),
        "missing_judged_predictions": 0, "excluded_unjudged_pairs": len(excluded),
        "jobs_sufficient_for_k10": sum(c["judged_pairs"] >= 10 for c in coverage),
        "review_entries": len(review), "flagged_pairs": len({validation.pair(r) for r in review}),
        "concern_counts": dict(sorted(Counter(r["concern"] for r in review).items())),
        "score_max_absolute_differences": structural["score_max_absolute_differences"],
        "missing_fairness_top10_judgments_outside_scope": structural["missing_fairness_top10_judgments"],
        "screening_limitations": "Literal note checks only; no independent relabeling, semantic verification or inter-annotator agreement",
        "label_policy": "All approved workbook labels retained unchanged, including flags; legacy ratings not merged",
        "research_document_alignment": "Pending verification",
        "research_document_alignment_blocks_development": False,
    }
    artifacts = {
        "pooled_evaluation_dataset.csv": validation.csv_text(rows, list(rows[0])),
        "annotation_review_log.csv": validation.csv_text(review, REVIEW_COLUMNS),
        "judged_pool_coverage.csv": validation.csv_text(coverage, list(coverage[0])),
        "excluded_unjudged_pairs.csv": validation.csv_text(excluded, [*validation.KEY, "reason"]),
        "prediction_file_inventory.csv": validation.csv_text(inventory, list(inventory[0])),
        "validation_summary.json": json.dumps(summary, indent=2) + "\n",
    }
    validation.require(all(validation.sha256(root / p) == digest for p, digest in hashes.items()),
                       "An input changed during pooled validation; retry")
    return artifacts, summary


def publish_pooled(root: Path, artifacts: dict[str, str], summary: dict) -> Path:
    """Publish immutable run and requested review-log copy without overwriting edits."""
    target = root / "results" / "annotation_review_log.csv"
    content = artifacts["annotation_review_log.csv"].encode("utf-8")
    validation.require(target.resolve().is_relative_to(root.resolve()), "Review log escapes project")
    if target.exists():
        validation.require(target.read_bytes() == content,
                           "Existing annotation_review_log.csv differs; preserve reviewer edits and reconcile explicitly")
    output = validation.write_review(root, artifacts, summary)
    if not target.exists():
        with target.open("xb") as stream:
            stream.write(content)
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--write-reports", action="store_true")
    args = parser.parse_args(argv)
    try:
        root = args.project_root.resolve()
        artifacts, summary = build_pooled(root)
        print(json.dumps({k: v for k, v in summary.items() if k not in {"inputs_sha256", "pipeline_sha256"}}, indent=2))
        if args.write_reports:
            print(f"Reports: {publish_pooled(root, artifacts, summary)}")
        return 0
    except (validation.ValidationError, OSError, csv.Error, ET.ParseError, KeyError, BadZipFile, json.JSONDecodeError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
