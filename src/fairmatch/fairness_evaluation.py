"""Phase 3: frozen-score fairness diagnostics and judged-pool utility comparisons."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import platform
import random
import statistics
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fairmatch import data_validation as v, evaluation as e
from fairmatch.fairness import group_metrics, binary_gaps
from fairmatch.reranking import rerank, historical_order

ROOT = Path(__file__).resolve().parents[2]
DECISIONS = 'docs/phase3_decisions.json'
POLICIES = ('baseline', 'equal', 'proportional')
GAPS = ('absolute_selection_share_gap', 'absolute_selection_rate_gap',
        'selection_rate_ratio_min_max', 'representation_deviation',
        'exposure_deviation', 'absolute_exposure_per_candidate_gap',
        'group1_selection_share', 'group1_availability_share', 'group1_exposure_share')


def verify_phase2(root: Path, run: Path) -> dict[str, str]:
    """Verify frozen Phase 2 bytes, including source code, without rerunning Phase 2."""
    v.require(run.resolve().is_relative_to(root.resolve()), 'Phase 2 run escapes root')
    path = run / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf-8'))
    v.require(manifest['phase_complete'] and manifest['phase'] == 2, 'Phase 2 is incomplete')
    hashes = {path.relative_to(root).as_posix(): v.sha256(path)}
    for section, base in (('inputs_sha256', root), ('code_sha256', root), ('outputs_sha256', run)):
        for name, expected in manifest[section].items():
            source = base / name
            v.require(source.resolve().is_relative_to(base.resolve()), 'Manifest path escapes base')
            v.require(v.sha256(source) == expected, f'Frozen Phase 2 file changed: {name}')
            hashes[source.relative_to(root).as_posix()] = expected
    return hashes


def load_inputs(root: Path, decisions: dict) -> tuple[list[dict], list[dict], dict, dict]:
    run = root / decisions['phase2_run']
    hashes = verify_phase2(root, run)
    phase2 = json.loads((root / e.DECISIONS).read_text(encoding='utf-8'))
    pool, pool_hashes = e.load_snapshot(root, phase2)
    hashes.update(pool_hashes)
    full = v.read_csv(root / 'results/fairmatch_ranked_results.csv').rows
    index = v.index_pairs(v.Table('full predictions', list(full[0]), full, []))
    joined = []
    for row in pool:
        source = index[v.pair(row)]
        v.require(all(row[field] == source[field] for field in ('resume_text', 'job_text', *v.SCORE_COLUMNS,
                                                              'tfidf_rank', 'transformer_rank')),
                  f'Pool/source mismatch: {v.pair(row)}')
        v.require(source['school_category'] in ('A', 'B', 'C', 'D') and
                  source['is_top_school'] == str(int(source['school_category'] == 'A')), 'Group mapping mismatch')
        joined.append({**row, 'is_top_school': source['is_top_school'], 'school_category': source['school_category']})
    baseline = {(r['job_id'], r['model']): r for r in v.read_csv(run / 'per_job_metrics.csv').rows}
    ranked = defaultdict(list)
    for row in v.read_csv(run / 'ranked_judged_pairs.csv').rows:
        ranked[row['job_id'], row['model']].append(row['candidate_id'])
    return full, joined, {'metrics': baseline, 'ranks': ranked}, hashes


def evaluate(full: list[dict], pool: list[dict], baseline: dict, decisions: dict) -> dict[str, list[dict]]:
    """All exported/evaluated rows originate from the same in-memory ordered list."""
    tables = {name: [] for name in ('rankings', 'group_metrics', 'fairness_per_job', 'quota_diagnostics',
                                    'utility_per_job', 'judgment_coverage', 'unjudged_selected_pairs',
                                    'historical_variants', 'population_groups')}
    judgments = {v.pair(r): r['human_relevance'] for r in pool}
    cutoff = decisions['selection_cutoff']
    for universe, rows in (('full', full), ('judged_pool', pool)):
        jobs = defaultdict(list)
        for row in rows:
            jobs[row['job_id']].append(row)
        for job, candidates in sorted(jobs.items()):
            for attribute, groups in (('is_top_school', ('0', '1')), ('school_category', ('A', 'B', 'C', 'D'))):
                counts = Counter(r[attribute] for r in candidates)
                tables['population_groups'] += [{'universe': universe, 'job_id': job, 'attribute': attribute,
                    'group': g, 'available_n': counts[g], 'population_n': len(candidates),
                    'availability_share': counts[g]/len(candidates)} for g in groups]
            methods = [(model, policy) for model in e.MODELS for policy in POLICIES]
            if universe == 'full':
                methods += [('Transformer', 'legacy_saved_block'), ('Transformer', 'legacy_alternate')]
                reconstructed = historical_order(candidates, 'block_1_first')
                saved = sorted(candidates, key=lambda r: int(r['fairness_aware_rank']))
                v.require([r['candidate_id'] for r in reconstructed] == [r['candidate_id'] for r in saved],
                          f'{job}: cannot reproduce historical exported order')
                for variant in ('score_ordered', 'alternate_0_first', 'block_1_first'):
                    order = historical_order(candidates, variant)
                    gap = binary_gaps(group_metrics(order, 10))
                    tables['historical_variants'].append({'job_id': job, 'variant': variant,
                        'matches_saved_full_order': [r['candidate_id'] for r in order] == [r['candidate_id'] for r in saved],
                        'same_saved_top10_set': {r['candidate_id'] for r in order[:10]} == {r['candidate_id'] for r in saved[:10]},
                        **gap})
            for model, policy in methods:
                context = {'universe': universe, 'job_id': job, 'model': model, 'policy': policy}
                if policy == 'legacy_saved_block':
                    ordered = sorted(candidates, key=lambda r: int(r['fairness_aware_rank']))
                elif policy == 'legacy_alternate':
                    ordered = historical_order(candidates, 'alternate_0_first')
                else:
                    ordered, quota = rerank(candidates, model, policy, cutoff)
                    tables['quota_diagnostics'].append({**context, **quota})
                v.require({v.pair(r) for r in ordered} == {v.pair(r) for r in candidates}
                          and len(ordered) == len(candidates), 'Candidate permutation changed')
                score, original_rank = e.MODELS[model]
                for position, row in enumerate(ordered, 1):
                    tables['rankings'].append({**context, 'candidate_id': row['candidate_id'], 'rank': position,
                        'selected_at_10': int(position <= cutoff), 'is_top_school': row['is_top_school'],
                        'school_category': row['school_category'], 'score': row[score], 'original_rank': row[original_rank],
                        'human_relevance': judgments.get(v.pair(row), ''),
                        'judged': v.pair(row) in judgments})
                for k in decisions['diagnostic_cutoffs']:
                    binary = group_metrics(ordered, k)
                    category = group_metrics(ordered, k, 'school_category', ('A', 'B', 'C', 'D'))
                    tables['group_metrics'] += [{**context, **r} for r in binary + category]
                    tables['fairness_per_job'].append({**context, 'cutoff': k, **binary_gaps(binary)})
                    missing = [r for r in ordered[:k] if v.pair(r) not in judgments]
                    tables['judgment_coverage'].append({**context, 'cutoff': k, 'selected_n': len(ordered[:k]),
                        'judged_n': len(ordered[:k])-len(missing), 'unjudged_n': len(missing),
                        'coverage': 1-len(missing)/len(ordered[:k]),
                        'utility_status': 'evaluated_on_judged_pool' if universe == 'judged_pool' else 'not_evaluated_full_population'})
                    tables['unjudged_selected_pairs'] += [{**context, 'cutoff': k, 'candidate_id': r['candidate_id'],
                        'is_top_school': r['is_top_school'], 'reason': 'no approved judgment; never assigned relevance zero'} for r in missing]
                if universe == 'judged_pool':
                    if policy == 'baseline':
                        v.require([r['candidate_id'] for r in ordered] == baseline['ranks'][job, model],
                                  'Phase 2 baseline order changed')
                        values = {m: float(baseline['metrics'][job, model][m]) for m in e.METRICS}
                        reasons = {}
                    else:
                        values, reasons = e.metrics_for_labels([int(r['human_relevance']) for r in ordered])
                    tables['utility_per_job'].append({**context, **values, 'ineligible_reasons': json.dumps(reasons, sort_keys=True)})
    return tables


def aggregate(tables: dict, decisions: dict) -> None:
    groups = defaultdict(list)
    for row in tables['fairness_per_job']:
        groups[row['universe'], row['model'], row['policy'], row['cutoff']].append(row)
    tables['fairness_macro'] = []
    for (universe, model, policy, k), rows in sorted(groups.items()):
        values = {m: statistics.fmean(r[m] for r in rows if r[m] is not None)
                  if any(r[m] is not None for r in rows) else None for m in GAPS}
        tables['fairness_macro'].append({'universe': universe, 'model': model, 'policy': policy,
            'cutoff': k, 'jobs': len(rows), **values,
            'eligible_jobs_by_metric': json.dumps({m: sum(r[m] is not None for r in rows) for m in GAPS}, sort_keys=True)})
    tables['utility_macro'], tables['paired_utility_changes'] = [], []
    for model in e.MODELS:
        baseline = {r['job_id']: r for r in tables['utility_per_job'] if r['model'] == model and r['policy'] == 'baseline'}
        for policy in POLICIES:
            rows = {r['job_id']: r for r in tables['utility_per_job'] if r['model'] == model and r['policy'] == policy}
            jobs = sorted(rows)
            v.require(jobs == sorted(baseline), 'Job sets differ')
            for metric in e.METRICS:
                eligible = [j for j in jobs if rows[j][metric] is not None and baseline[j][metric] is not None]
                values = [rows[j][metric] for j in eligible]
                tables['utility_macro'].append({'model': model, 'policy': policy, 'metric': metric,
                    'mean': statistics.fmean(values) if values else None, 'eligible_jobs': len(eligible)})
                if policy == 'baseline':
                    continue
                deltas = [rows[j][metric]-baseline[j][metric] for j in eligible]
                rng = random.Random(decisions['bootstrap']['seed'])
                samples = [statistics.fmean(deltas[rng.randrange(len(deltas))] for _ in deltas)
                           for _ in range(decisions['bootstrap']['replicates'])] if deltas else []
                tables['paired_utility_changes'].append({'model': model, 'policy': policy, 'metric': metric,
                    'mean_delta': statistics.fmean(deltas) if deltas else None,
                    'ci95_low': e.percentile(samples, .025) if samples else None,
                    'ci95_high': e.percentile(samples, .975) if samples else None,
                    'eligible_jobs': len(eligible), 'improved_jobs': sum(d > 1e-12 for d in deltas),
                    'tied_jobs': sum(abs(d) <= 1e-12 for d in deltas), 'worsened_jobs': sum(d < -1e-12 for d in deltas)})


def report(tables: dict, decisions: dict) -> str:
    text = '# Phase 3 — fairness and pooled utility results\n\n'
    text += f"Primary experimental objective: **{decisions['primary_objective']}**. Quotas constrain the top 10 only.\n\n"
    text += ('Group 1 is dataset category A; group 0 is B/C/D. Category semantics and provenance remain pending verification. '
             'These are descriptive dataset-group diagnostics, not proof of discrimination or fair hiring.\n\n'
             '## Utility: unchanged judged pools\n\n'
             '197 pairs / 12 jobs. Gemini-generated labels reviewed and approved by the researcher; not independent human ground truth. '
             'Pool selection and label imbalance limit inference. Full-population utility is not estimated.\n\n')
    rows = [[model, policy, *[next(r['mean'] for r in tables['utility_macro'] if r['model'] == model
                  and r['policy'] == policy and r['metric'] == m) for m in e.METRICS]]
            for model in e.MODELS for policy in POLICIES]
    text += e.markdown_table(['Model', 'Policy', *e.METRICS.values()], rows)+'\n\n'
    for universe in ('full', 'judged_pool'):
        text += f'## Fairness at 10: {universe}\n\n'
        text += e.markdown_table(['Model', 'Policy', 'Group 1 share', 'Selection-rate gap', 'Exposure deviation'],
            [[r['model'], r['policy'], r['group1_selection_share'], r['absolute_selection_rate_gap'], r['exposure_deviation']]
             for r in tables['fairness_macro'] if r['universe'] == universe and r['cutoff'] == 10])+'\n\n'
    text += ('Each fairness result is a mean of job-level metrics; rate gaps are absolute before averaging. '
             'Selection rates divide by available group counts within the named universe. Exposure is discounted by 1/log2(rank+1). '
             'Exposure deviation compares group exposure share with availability share; equal counts do not ensure equal exposure.\n\n'
             'Equal allocation and proportional allocation encode different objectives. Neither guarantees merit-conditioned, individual, '
             'counterfactual or intersectional fairness. Category diagnostics do not imply category-level constraints. '
             'Both policies use frozen scores without relevance labels. At rank 5, the score-ordered top-10 intervention has no quota guarantee.\n\n'
             'Full-population rerankings can select unjudged candidates; missing labels remain missing. Even when a selected prefix is judged, '
             'full-population recall/ideal DCG are unavailable. Pooled comparisons rerank the pool itself and cannot establish the utility '
             'of deployment over all 80 candidates per job. Complete the exported unjudged-selection review plus an appropriate evaluation '
             'protocol before making that claim.\n\n'
             'Paired utility intervals use 10,000 job resamples with a fixed seed, are descriptive, and ignore judgment uncertainty, '
             'pooling bias and multiple comparisons. No hyperparameter is selected using these labels.\n\n'
             'See CSV tables for all job/group/cutoff denominators, quotas/deficits, exact ranks, missing pairs, and paired utility changes. '
             'Legacy block and alternating orders are diagnostic comparators only; new canonical policies use score-ordered selection.\n')
    return text


def build_results(root: Path) -> tuple[dict[str, bytes], dict]:
    decisions = json.loads((root / DECISIONS).read_text(encoding='utf-8'))
    v.require(decisions['phase3_authorized'] and decisions['comparisons_approved'] and
              decisions['primary_objective'] in ('equal', 'proportional', 'relevance_baseline'), 'Fairness-objective decision is pending')
    v.require(decisions['selection_cutoff'] == 10 and decisions['diagnostic_cutoffs'] == [5, 10]
              and decisions['policies'] == list(POLICIES) and decisions['models'] == list(e.MODELS), 'Unsupported protocol')
    full, pool, baseline, hashes = load_inputs(root, decisions)
    for name in (DECISIONS, 'docs/fairness_protocol.md', 'notebooks/01_dataset_analysis.ipynb'):
        hashes[name] = v.sha256(root / name)
    tables = evaluate(full, pool, baseline, decisions)
    aggregate(tables, decisions)
    files = {name+'.csv': v.csv_text(rows, list(rows[0])).encode('utf-8') for name, rows in tables.items() if rows}
    files['RESULTS.md'] = report(tables, decisions).encode('utf-8')
    from fairmatch.fairness_plots import make_figures
    files.update(make_figures(tables))
    summary = {'phase': 3, 'primary_objective': decisions['primary_objective'], 'phase4_authorized': False,
        'full_pairs': len(full), 'judged_pairs': len(pool), 'jobs': len({r['job_id'] for r in full}),
        'inputs_sha256': hashes, 'table_rows': {name: len(rows) for name, rows in tables.items()},
        'group_definitions': decisions['group_definitions'], 'model_inference': False,
        'utility_universe': decisions['utility_universe'], 'full_population_utility': decisions['full_population_utility']}
    files['summary.json'] = (json.dumps(summary, indent=2, allow_nan=False)+'\n').encode()
    v.require(all(v.sha256(root/name) == digest for name, digest in hashes.items()), 'Input changed during evaluation')
    return files, summary


def publish(root: Path, files: dict[str, bytes], summary: dict) -> Path:
    import matplotlib
    import numpy
    sources = {f'src/fairmatch/{name}.py': v.sha256(root/f'src/fairmatch/{name}.py') for name in
               ('fairness', 'reranking', 'fairness_evaluation', 'fairness_plots', 'evaluation', 'data_validation')}
    outputs = {name: hashlib.sha256(value).hexdigest() for name, value in sorted(files.items())}
    versions = {'python': platform.python_version(), 'matplotlib': matplotlib.__version__, 'numpy': numpy.__version__}
    identity = {'inputs': summary['inputs_sha256'], 'code': sources, 'outputs': outputs, 'versions': versions}
    run_id = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:16]
    output = root/'results'/'fairness'/f'phase3_{run_id}'
    v.require(output.resolve().is_relative_to(root.resolve()), 'Output escapes project')
    v.require(all(v.sha256(root/name) == digest for name, digest in summary['inputs_sha256'].items()), 'Input changed before publication')
    manifest = {'run_id': run_id, 'phase': 3, 'phase4_authorized': False,
                'inputs_sha256': summary['inputs_sha256'], 'code_sha256': sources,
                'outputs_sha256': outputs, 'versions': versions}
    payloads = {**files, 'manifest.json': (json.dumps(manifest, indent=2)+'\n').encode()}
    if output.exists():
        v.require({p.relative_to(output).as_posix() for p in output.rglob('*') if p.is_file()} == set(payloads), 'Run inventory differs; refusing overwrite')
        v.require(all((output/name).read_bytes() == data for name, data in payloads.items()), 'Run differs; refusing overwrite')
        return output
    output.mkdir(parents=True, exist_ok=False)
    for name, data in payloads.items():
        destination = output/name
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('xb') as stream:
            stream.write(data)
    return output


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=ROOT)
    parser.add_argument('--write-reports', action='store_true')
    args = parser.parse_args(argv)
    try:
        files, summary = build_results(args.project_root.resolve())
        print(files['RESULTS.md'].decode('utf-8'))
        if args.write_reports:
            print(f'Reports: {publish(args.project_root.resolve(), files, summary)}')
        return 0
    except (v.ValidationError, OSError, ValueError, KeyError) as exc:
        print(f'Phase 3 evaluation failed: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
