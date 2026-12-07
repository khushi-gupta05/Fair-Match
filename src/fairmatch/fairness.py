"""Descriptive representation, selection and discounted-exposure diagnostics.

No causal, legal, demographic or merit-conditioned fairness claims are implied.
"""

from __future__ import annotations

from collections import Counter
import math

from .data_validation import require


def group_metrics(ordered: list[dict], k: int, attribute: str = 'is_top_school',
                  groups: tuple[str, ...] = ('0', '1')) -> list[dict]:
    """Available group count is the selection-rate/per-candidate-exposure denominator.

    Exposure at position r is 1/log2(r+1) for r<=k and zero otherwise.
    Group shares use effective selections min(k,N); eligibility is explicit.
    Absent groups have zero shares but undefined selection rates/mean exposure.
    """
    require(type(k) is int and k > 0, 'Cutoff must be a positive integer')
    require(bool(groups) and len(set(groups)) == len(groups), 'Groups must be unique')
    require(all(r[attribute] in groups for r in ordered), 'Unexpected or missing group')
    require(len({(r['job_id'], r['candidate_id']) for r in ordered}) == len(ordered), 'Duplicate pair')
    require(len({r['job_id'] for r in ordered}) <= 1, 'Measure one job at a time')
    n, selected = len(ordered), ordered[:k]
    available = Counter(r[attribute] for r in ordered)
    counts = Counter(r[attribute] for r in selected)
    exposure = {g: math.fsum(1/math.log2(i+1) for i, row in enumerate(selected, 1)
                             if row[attribute] == g) for g in groups}
    total_exposure = math.fsum(exposure.values())
    return [{'attribute': attribute, 'group': g, 'cutoff': k, 'eligible_at_k': n >= k,
             'population_n': n, 'available_n': available[g], 'selected_n': counts[g],
             'effective_selected_n': len(selected),
             'availability_share': available[g]/n if n else None,
             'selection_share': counts[g]/len(selected) if selected else None,
             'selection_rate': counts[g]/available[g] if available[g] else None,
             'exposure': exposure[g],
             'exposure_share': exposure[g]/total_exposure if total_exposure else None,
             'exposure_per_candidate': exposure[g]/available[g] if available[g] else None}
            for g in groups]


def binary_gaps(metrics: list[dict]) -> dict:
    """Absolute gaps use both observed groups; absent-group comparisons are NA.

    Symmetric rate ratio min/max is a descriptive number, not a legal test.
    Both-zero rates produce NA (zero denominator), not an automatic pass.
    """
    by_group = {r['group']: r for r in metrics}
    require(set(by_group) == {'0', '1'} and len(metrics) == 2, 'Expected two binary groups')
    a, b = by_group['0'], by_group['1']
    defined = a['available_n'] > 0 and b['available_n'] > 0
    values = {}
    for field in ('selection_share', 'selection_rate', 'exposure_per_candidate'):
        values[f'absolute_{field}_gap'] = abs(a[field]-b[field]) if defined else None
    rates = [r['selection_rate'] for r in metrics]
    values['selection_rate_ratio_min_max'] = min(rates)/max(rates) if defined and max(rates) else None
    values['representation_deviation'] = abs(b['selection_share']-b['availability_share']) if a['population_n'] else None
    values['exposure_deviation'] = abs(b['exposure_share']-b['availability_share']) if a['population_n'] else None
    values['group1_selection_share'] = b['selection_share']
    values['group1_availability_share'] = b['availability_share']
    values['group1_exposure_share'] = b['exposure_share']
    values['groups_present'] = sum(r['available_n'] > 0 for r in metrics)
    return values
