"""Deterministic, binary-group quota selection; score-ordered selected prefix.

Policies constrain membership at the configured selection cutoff, not every prefix.
No labels are used. All candidates are returned exactly once; input is not mutated.
"""

from __future__ import annotations

from collections import Counter
import math

from .evaluation import MODELS, rank_pool
from .data_validation import require


def validate_candidates(rows: list[dict], model: str) -> None:
    require(model in MODELS, f"Unknown model: {model}")
    require(len({r['job_id'] for r in rows}) <= 1, "Rerank one job at a time")
    require(len({r['candidate_id'] for r in rows}) == len(rows), "Duplicate candidate")
    score, rank = MODELS[model]
    for row in rows:
        require(row['is_top_school'] in ('0', '1'), "Binary group must be string 0 or 1")
        require(math.isfinite(float(row[score])), "Score must be finite")
        require(float(row[rank]).is_integer() and int(row[rank]) > 0, "Invalid original rank")


def rerank(rows: list[dict], model: str, policy: str, k: int = 10) -> tuple[list[dict], dict]:
    """Largest-remainder integer quotas; odd/tied seat goes to better group head.

    Equal quotas include both defined groups even when one is absent. Infeasible
    seats are filled from the best remaining scores and disclosed as deficits.
    Proportional quotas use this job's input universe, never corpus-wide counts.
    """
    require(type(k) is int and k > 0, "Selection cutoff must be a positive integer")
    require(policy in ('baseline', 'equal', 'proportional'), "Unknown quota policy")
    validate_candidates(rows, model)
    ordered = rank_pool(rows, model)
    n = len(ordered)
    slots = min(k, n)
    counts = Counter(r['is_top_school'] for r in ordered)
    # Integer arithmetic preserves exact remainder ties (no floating-point bias).
    weights = {'0': 1, '1': 1} if policy == 'equal' else {g: counts[g] for g in ('0', '1')}
    denominator = sum(weights.values()) or 1
    targets = {g: slots * weights[g] // denominator for g in weights}
    heads = {g: next((i for i, r in enumerate(ordered) if r['is_top_school'] == g), n)
             for g in weights}
    priority = sorted(weights, key=lambda g: (-(slots * weights[g] % denominator), heads[g], g))
    for g in priority[:slots - sum(targets.values())]:
        targets[g] += 1
    if policy == 'baseline':
        selected = ordered[:slots]
        targets = dict(Counter(r['is_top_school'] for r in selected))
        targets = {g: targets.get(g, 0) for g in ('0', '1')}
    else:
        selected = [r for g in ('0', '1') for r in
                    [x for x in ordered if x['is_top_school'] == g][:targets[g]]]
        selected_ids = {r['candidate_id'] for r in selected}
        selected += [r for r in ordered if r['candidate_id'] not in selected_ids][:slots - len(selected)]
    selected_ids = {r['candidate_id'] for r in selected}
    result = [r for r in ordered if r['candidate_id'] in selected_ids]
    result += [r for r in ordered if r['candidate_id'] not in selected_ids]
    actual = Counter(r['is_top_school'] for r in result[:slots])
    details = {'selection_cutoff': k, 'effective_slots': slots, 'shortfall_total': k - slots}
    for g in ('0', '1'):
        details.update({f'available_{g}': counts[g], f'target_{g}': targets[g],
                        f'selected_{g}': actual[g], f'deficit_{g}': max(0, targets[g] - counts[g])})
    require(len(result) == n and len({r['candidate_id'] for r in result}) == n, "Permutation failure")
    return result, details


def historical_order(rows: list[dict], variant: str) -> list[dict]:
    """Audit-only reconstructions of notebook cells 18, 64/65 and 75 (K=10).

    Uses the explicit Phase 2 tie rule; saved cell-75 ranks remain authoritative.
    For the current data both groups have at least five members in each full job.
    """
    validate_candidates(rows, 'Transformer')
    ordered = rank_pool(rows, 'Transformer')
    groups = {g: [r for r in ordered if r['is_top_school'] == g] for g in ('0', '1')}
    require(variant in ('score_ordered', 'alternate_0_first', 'block_1_first'), "Unknown historical variant")
    if variant == 'alternate_0_first':
        selected = [groups[g][i] for i in range(len(rows)) for g in ('0', '1') if i < len(groups[g])][:10]
    else:
        selected = groups['1'][:5] + groups['0'][:5]
        ids = {r['candidate_id'] for r in selected}
        selected += [r for r in ordered if r['candidate_id'] not in ids][:max(0, 10-len(selected))]
        if variant == 'score_ordered':
            selected = rank_pool(selected, 'Transformer')
    ids = {r['candidate_id'] for r in selected}
    return selected + [r for r in ordered if r['candidate_id'] not in ids]
