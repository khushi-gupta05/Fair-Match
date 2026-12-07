"""Phase 2: deterministic evaluation of a frozen judged pool, without model inference."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import platform
import random
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import data_validation as v
else:
    import data_validation as v

ROOT = Path(__file__).resolve().parents[2]
DECISIONS = "docs/phase2_decisions.json"
MODELS = {"TF-IDF": ("tfidf_score", "tfidf_rank"), "Transformer": ("transformer_score", "transformer_rank")}
METRICS = {"precision_at_5": "Precision@5", "precision_at_10": "Precision@10",
           "pooled_recall_at_5": "Pooled Recall@5", "pooled_recall_at_10": "Pooled Recall@10",
           "reciprocal_rank": "MRR", "ndcg_at_5": "nDCG@5", "ndcg_at_10": "nDCG@10"}


def metrics_for_labels(labels: list[int], cutoffs: tuple[int, ...] = (5, 10)) -> tuple[dict, dict]:
    """Input is a complete job pool in ranked order; IDCG uses the entire pool."""
    v.require(all(type(label) is int and 0 <= label <= 3 for label in labels), "Labels must be integers 0-3")
    v.require(bool(cutoffs) and all(type(k) is int and k > 0 for k in cutoffs), "Cutoffs must be positive integers")
    relevant = sum(label >= 2 for label in labels)
    first = next((i for i, label in enumerate(labels, 1) if label >= 2), None)
    values = {"reciprocal_rank": (1 / first if first else 0.0) if labels else None}
    reasons = {} if labels else {"reciprocal_rank": "empty_pool"}
    ideal = sorted(labels, reverse=True)
    for k in cutoffs:
        names = (f"precision_at_{k}", f"pooled_recall_at_{k}", f"ndcg_at_{k}")
        if len(labels) < k:
            values.update(dict.fromkeys(names, None))
            reasons.update(dict.fromkeys(names, "fewer_judgments_than_cutoff"))
            continue
        hits = sum(label >= 2 for label in labels[:k])
        values[names[0]] = hits / k
        values[names[1]] = hits / relevant if relevant else None
        if not relevant:
            reasons[names[1]] = "no_binary_relevant_judgments"
        dcg = math.fsum((2**label - 1) / math.log2(i + 1) for i, label in enumerate(labels[:k], 1))
        idcg = math.fsum((2**label - 1) / math.log2(i + 1) for i, label in enumerate(ideal[:k], 1))
        values[names[2]] = dcg / idcg if idcg else None
        if not idcg:
            reasons[names[2]] = "zero_ideal_dcg"
    return values, reasons


def rank_pool(rows: list[dict], model: str) -> list[dict]:
    score, rank = MODELS[model]
    return sorted(rows, key=lambda r: (-float(r[score]), int(r[rank]), r["candidate_id"]))


def evaluate_rows(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    table = v.Table("frozen judged pool", list(rows[0]) if rows else [], rows, [])
    v.require(bool(rows), "Empty evaluation dataset")
    v.require_columns(table, (*v.KEY, "human_relevance", "original_relevance", *v.SCORE_COLUMNS,
                              "tfidf_rank", "transformer_rank", "unresolved_concerns"))
    v.index_pairs(table)
    v.validate_ratings(table, "human_relevance", {"0", "1", "2", "3"}, allow_blank=False)
    jobs = defaultdict(list)
    for row in rows:
        v.require(row["human_relevance"] == row["original_relevance"], "Raw relevance changed")
        for score, rank in MODELS.values():
            low = 0 if score == "tfidf_score" else -1
            v.require(low <= v.number(row[score], score) <= 1, f"Invalid {score}")
            v.require(v.number(row[rank], rank, integer=True) > 0, "Original rank must be positive")
        jobs[row["job_id"]].append(row)
    per_job, ranked = [], []
    for job, pool in sorted(jobs.items()):
        for model, (score, rank) in MODELS.items():
            v.require(len({r[rank] for r in pool}) == len(pool), f"{job}: duplicate original ranks for {model}")
            ordered = rank_pool(pool, model)
            labels = [int(r["human_relevance"]) for r in ordered]
            values, reasons = metrics_for_labels(labels)
            per_job.append({"job_id": job, "model": model, "judged_pairs": len(pool),
                            "relevant_judged_pairs": sum(label >= 2 for label in labels),
                            **{m: values[m] for m in METRICS}, "ineligible_reasons": json.dumps(reasons, sort_keys=True)})
            for position, row in enumerate(ordered, 1):
                ranked.append({"job_id": job, "model": model, "candidate_id": row["candidate_id"],
                               "pooled_rank": position, "original_rank": row[rank], "score": row[score],
                               "human_relevance": row["human_relevance"], "binary_relevance": int(int(row["human_relevance"]) >= 2),
                               "unresolved_concerns": row["unresolved_concerns"]})
    return per_job, ranked


def percentile(values: list[float], probability: float) -> float:
    ordered = sorted(values)
    index = (len(ordered) - 1) * probability
    low, high = math.floor(index), math.ceil(index)
    return ordered[low] + (ordered[high] - ordered[low]) * (index - low)


def summarize(per_job: list[dict], replicates: int, seed: int) -> tuple[list[dict], list[dict], list[dict]]:
    v.require(type(replicates) is int and replicates > 0, "Bootstrap replicates must be positive")
    groups = {model: {r["job_id"]: r for r in per_job if r["model"] == model} for model in MODELS}
    v.require(set(groups["TF-IDF"]) == set(groups["Transformer"]), "Models have different job sets")
    macro, comparisons, paired = [], [], []
    for metric, label in METRICS.items():
        jobs = sorted(job for job, row in groups["TF-IDF"].items() if row[metric] is not None)
        v.require(jobs == sorted(job for job, row in groups["Transformer"].items() if row[metric] is not None),
                  f"{metric}: different eligible jobs")
        a = [groups["TF-IDF"][j][metric] for j in jobs]
        b = [groups["Transformer"][j][metric] for j in jobs]
        differences = [y - x for x, y in zip(a, b)]
        for job, x, y, delta in zip(jobs, a, b, differences):
            paired.append({"job_id": job, "metric": metric, "tfidf": x, "transformer": y, "difference": delta})
        samples = {"TF-IDF": [], "Transformer": [], "difference": []}
        if jobs:
            rng = random.Random(seed)  # Identical job resamples across metrics with the same eligible jobs.
            for _ in range(replicates):
                indices = [rng.randrange(len(jobs)) for _ in jobs]
                x = statistics.fmean(a[i] for i in indices)
                y = statistics.fmean(b[i] for i in indices)
                samples["TF-IDF"].append(x)
                samples["Transformer"].append(y)
                samples["difference"].append(y - x)
        def bounds(key):
            return (percentile(samples[key], .025), percentile(samples[key], .975)) if jobs else (None, None)
        for model, scores in (("TF-IDF", a), ("Transformer", b)):
            low, high = bounds(model)
            macro.append({"model": model, "metric": metric, "display_name": label,
                          "mean": statistics.fmean(scores) if scores else None,
                          "ci95_low": low, "ci95_high": high, "eligible_jobs": len(jobs),
                          "eligible_job_ids": ";".join(jobs)})
        low, high = bounds("difference")
        comparisons.append({"metric": metric, "display_name": label,
                            "transformer_minus_tfidf": statistics.fmean(differences) if jobs else None,
                            "ci95_low": low, "ci95_high": high, "eligible_jobs": len(jobs),
                            "transformer_wins": sum(d > 1e-12 for d in differences),
                            "ties": sum(abs(d) <= 1e-12 for d in differences),
                            "tfidf_wins": sum(d < -1e-12 for d in differences)})
    return macro, comparisons, paired


def load_snapshot(root: Path, decisions: dict) -> tuple[list[dict], dict[str, str]]:
    snapshot = root / decisions["phase1_snapshot"]
    v.require(snapshot.resolve().is_relative_to(root.resolve()), "Snapshot escapes project")
    manifest_path = snapshot / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    v.require(manifest["phase_1_complete"] is True and manifest["phase_2_readiness"] == "READY", "Phase 1 snapshot not ready")
    hashes = {manifest_path.relative_to(root).as_posix(): v.sha256(manifest_path)}
    for relative, digest in manifest["inputs_sha256"].items():
        path = root / relative
        v.require(path.resolve().is_relative_to(root.resolve()), "Input escapes project")
        v.require(v.sha256(path) == digest, f"Phase 1 input changed: {relative}")
        hashes[relative] = digest
    for name, digest in manifest["outputs_sha256"].items():
        path = snapshot / name
        v.require(path.resolve().is_relative_to(snapshot.resolve()), "Snapshot output escapes run")
        v.require(v.sha256(path) == digest, f"Frozen artifact changed: {name}")
        hashes[path.relative_to(root).as_posix()] = digest
    rows = v.read_csv(snapshot / "pooled_evaluation_dataset.csv").rows
    return rows, hashes


def markdown_table(headers: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        lines.append("| " + " | ".join("NA" if x is None else f"{x:.6f}" if isinstance(x, float) else str(x) for x in row) + " |")
    return "\n".join(lines)


def make_report(per_job, macro, comparisons, summary) -> str:
    table = markdown_table(["Metric", "TF-IDF", "Transformer", "Delta (T−TF)", "Paired 95% CI"],
        [[METRICS[m], *[next(r["mean"] for r in macro if r["metric"] == m and r["model"] == model) for model in MODELS],
          d["transformer_minus_tfidf"], f"[{d['ci95_low']:.6f}, {d['ci95_high']:.6f}]" if d["ci95_low"] is not None else "NA"]
         for m, d in zip(METRICS, comparisons)])
    report = "# FairMatch Phase 2 — pooled ranking results\n\n" + table + "\n\n"
    report += ("These are macro-averages over eligible job pools, not candidate-weighted means. "
               "Intervals are descriptive paired job-bootstrap 95% percentile intervals (10,000 resamples, seed 20261201). "
               "They do not model annotation error, selection bias or job-population representativeness; "
               "there is no multiple-comparison correction or confirmatory significance claim.\n\n"
               "## Data and interpretation limits\n\n"
               f"{summary['pairs']} judged pairs across {summary['jobs']} jobs. "
               f"Label counts: {summary['label_counts']}. {summary['binary_relevant_pairs']} pairs are binary relevant. "
               "Judgments were Gemini-generated and subsequently reviewed and approved by the project researcher. "
               "They are not independent human ground truth. All flags and labels were retained unchanged. "
               "The pool is the two models' saved top-10 union, not a random or exhaustive corpus sample. "
               "Recall and ideal DCG refer only to each judged pool. "
               "Binary metrics have limited discrimination because seven pools have no binary negatives. "
               "Perfect reciprocal rank means a relevant first candidate in this pool, not perfect overall ranking.\n\n"
               "Original ranks are retained in ranked_judged_pairs.csv; evaluation uses consecutive pooled positions. "
               "Ties use descending score, ascending original rank, then candidate ID. "
               "No new model, label, fairness experiment or embedding was generated.\n\n"
               "## Per-job results\n\nReciprocal rank below is RR for one job; its macro-average is MRR.\n\n")
    for model in MODELS:
        report += f"### {model}\n\n" + markdown_table(["Job", "Judged", "Relevant", *["RR" if m == "reciprocal_rank" else label for m, label in METRICS.items()]],
            [[r["job_id"], r["judged_pairs"], r["relevant_judged_pairs"], *[r[m] for m in METRICS]] for r in per_job if r["model"] == model]) + "\n\n"
    return report


def build_results(root: Path) -> tuple[dict[str, bytes], dict]:
    decision_path = root / DECISIONS
    decision_hash = v.sha256(decision_path)
    decisions = json.loads(decision_path.read_text(encoding="utf-8"))
    v.require(decisions["cutoffs"] == [5, 10] and decisions["binary_threshold"] == 2 and
              decisions["models"] == list(MODELS) and decisions["ndcg_gain"] == "2^relevance - 1",
              "Unsupported evaluation protocol")
    rows, hashes = load_snapshot(root, decisions)
    hashes[DECISIONS] = decision_hash
    hashes["docs/EVALUATION_PROTOCOL.md"] = v.sha256(root / "docs/EVALUATION_PROTOCOL.md")
    per_job, ranked = evaluate_rows(rows)
    bootstrap = decisions["bootstrap"]
    macro, comparisons, paired = summarize(per_job, bootstrap["replicates"], bootstrap["seed"])
    summary = {"phase": 2, "phase_complete": True, "phase3_authorized": False,
               "pairs": len(rows), "jobs": len({r["job_id"] for r in rows}),
               "label_counts": dict(sorted(Counter(r["human_relevance"] for r in rows).items())),
               "binary_relevant_pairs": sum(int(r["human_relevance"]) >= 2 for r in rows),
               "excluded_unjudged_pairs": 763, "model_prediction_regeneration": False,
               "bootstrap": bootstrap, "macro_results": macro, "paired_comparison": comparisons,
               "inputs_sha256": hashes}
    tables = {"per_job_metrics.csv": per_job, "macro_metrics.csv": macro,
              "paired_comparison.csv": comparisons, "per_job_differences.csv": paired,
              "ranked_judged_pairs.csv": ranked}
    files = {name: v.csv_text(table, list(table[0])).encode("utf-8") for name, table in tables.items()}
    files["summary.json"] = (json.dumps(summary, indent=2, allow_nan=False) + "\n").encode()
    files["RESULTS.md"] = make_report(per_job, macro, comparisons, summary).encode("utf-8")
    if __package__:
        from .evaluation_plots import make_figures
    else:
        from evaluation_plots import make_figures
    files.update(make_figures(rows, per_job, macro, comparisons, ranked))
    v.require(all(v.sha256(root / name) == digest for name, digest in hashes.items()), "Input changed during evaluation")
    return files, summary


def publish(root: Path, files: dict[str, bytes], summary: dict) -> Path:
    import matplotlib
    import numpy
    sources = {f"src/fairmatch/{name}": v.sha256(Path(__file__).with_name(name))
               for name in ("evaluation.py", "evaluation_plots.py", "data_validation.py")}
    outputs = {name: hashlib.sha256(value).hexdigest() for name, value in sorted(files.items())}
    identity = {"inputs": summary["inputs_sha256"], "code": sources, "outputs": outputs}
    run_id = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:16]
    output = root / "results" / "ranking" / f"phase2_{run_id}"
    v.require(output.resolve().is_relative_to(root.resolve()), "Output escapes project")
    v.require(all(v.sha256(root / name) == digest for name, digest in summary["inputs_sha256"].items()), "Input changed before publication")
    files = dict(files)
    manifest = {"run_id": run_id, "phase": 2, "phase_complete": True, "phase3_authorized": False,
                "inputs_sha256": summary["inputs_sha256"], "code_sha256": sources, "outputs_sha256": outputs,
                "versions": {"python": platform.python_version(), "matplotlib": matplotlib.__version__, "numpy": numpy.__version__}}
    files["manifest.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    if output.exists():
        v.require({p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()} == set(files), "Run inventory differs; refusing overwrite")
        for name, content in files.items():
            v.require((output / name).read_bytes() == content, f"Run differs: {name}; refusing overwrite")
        return output
    output.mkdir(parents=True, exist_ok=False)
    for name, content in files.items():
        destination = output / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("xb") as stream:
            stream.write(content)
    return output


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=ROOT)
    parser.add_argument("--write-reports", action="store_true")
    args = parser.parse_args(argv)
    try:
        root = args.project_root.resolve()
        files, summary = build_results(root)
        print(files["RESULTS.md"].decode("utf-8").split("## Data")[0])
        if args.write_reports:
            print(f"Reports: {publish(root, files, summary)}")
        return 0
    except (v.ValidationError, OSError, ValueError, KeyError) as exc:
        print(f"Evaluation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
