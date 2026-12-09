"""Static research figures from Phase 3 result tables; no scoring or label changes."""

import io
import statistics

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from .evaluation import METRICS, MODELS

POLICIES = ('baseline', 'equal', 'proportional')
NAMES = {'baseline': 'Baseline', 'equal': 'Equal quota', 'proportional': 'Proportional quota'}
COLORS = ('#555555', '#0072B2', '#D55E00')
POOL_NOTE = 'Judged pools only | Gemini-generated labels reviewed by researcher | Top-10 quotas; 12 jobs'
FULL_NOTE = 'Full candidate populations | Dataset-defined groups; category semantics unverified | Descriptive diagnostics'


def make_figures(tables):
    files, captions = {}, ['# Phase 3 figure captions\n']
    with plt.rc_context({'font.family': 'DejaVu Sans', 'font.size': 10,
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'pdf.fonttype': 42, 'svg.fonttype': 'none', 'svg.hashsalt': 'fairmatch-phase3-v1'}):
        def save(fig, name, caption, footer):
            fig.text(.5, .015, footer, ha='center', fontsize=9, color='#444444')
            for ext in ('png', 'svg', 'pdf'):
                stream = io.BytesIO()
                metadata = {'Creator': 'FairMatch Phase 3'}
                if ext == 'pdf':
                    metadata.update(CreationDate=None, ModDate=None)
                elif ext == 'svg':
                    metadata['Date'] = None
                else:
                    metadata = {'Software': 'FairMatch Phase 3'}
                fig.savefig(stream, format=ext, dpi=300, facecolor='white', metadata=metadata)
                files[f'figures/{name}.{ext}'] = stream.getvalue()
            plt.close(fig)
            captions.append(f'- **{name}:** {caption} PNG at 300 dpi, editable SVG and vector PDF.\n')

        jobs = sorted({r['job_id'] for r in tables['population_groups']})
        x = np.arange(len(jobs))
        fig, ax = plt.subplots(figsize=(12, 5.5))
        fig.subplots_adjust(bottom=.18, top=.84)
        for offset, universe, color in ((-.18, 'full', '#555555'), (.18, 'judged_pool', '#0072B2')):
            lookup = {r['job_id']: r['availability_share'] for r in tables['population_groups']
                      if r['universe'] == universe and r['attribute'] == 'is_top_school' and r['group'] == '1'}
            ax.bar(x+offset, [lookup[j] for j in jobs], width=.34, label=universe.replace('_', ' '), color=color)
        ax.set(xticks=x, xticklabels=jobs, ylim=(0, 1), ylabel='Group 1 availability share')
        ax.legend(ncol=2)
        fig.suptitle('Pool composition differs from the full candidate population', fontsize=16)
        save(fig, '01_group_availability', 'Group-1 availability per job in full versus judged populations. '
             'Different compositions change selection-rate denominators and proportional targets.', FULL_NOTE)

        fairness = {(r['universe'], r['model'], r['policy'], r['cutoff']): r for r in tables['fairness_macro']}
        fig, axes = plt.subplots(1, 3, figsize=(14, 5))
        fig.subplots_adjust(left=.06, right=.98, bottom=.22, top=.79, wspace=.35)
        for ax, field, label in zip(axes,
                ('absolute_selection_share_gap', 'absolute_selection_rate_gap', 'exposure_deviation'),
                ('Top-10 share gap', 'Selection-rate gap', 'Exposure / availability deviation')):
            for i, policy in enumerate(POLICIES):
                values = [fairness['full', model, policy, 10][field] for model in MODELS]
                bars = ax.bar(np.arange(2)+(i-1)*.24, values, width=.23, color=COLORS[i], label=NAMES[policy])
                ax.bar_label(bars, fmt='%.3f', fontsize=8, padding=3)
            ax.set(xticks=[0, 1], xticklabels=list(MODELS), title=label, ylabel='Mean absolute job-level difference')
            ax.set_ylim(0, max(.05, ax.get_ylim()[1]*1.2))
        axes[1].legend(loc='upper center', bbox_to_anchor=(.5, -.18), ncol=3)
        fig.suptitle('Fairness objectives yield different outcomes at rank 10', fontsize=16)
        save(fig, '02_full_population_fairness', 'Macro absolute disparities, calculated within each full job population. '
             'Equal share is a different target from equal selection rates or exposure proportional to availability.', FULL_NOTE)

        utility = {(r['model'], r['policy'], r['metric']): r['mean'] for r in tables['utility_macro']}
        fig, axes = plt.subplots(2, 4, figsize=(16, 8))
        fig.subplots_adjust(left=.055, right=.99, bottom=.13, top=.87, wspace=.32, hspace=.45)
        for ax, (metric, label) in zip(axes.flat, METRICS.items()):
            for i, policy in enumerate(POLICIES):
                bars = ax.bar(np.arange(2)+(i-1)*.25, [utility[model, policy, metric] for model in MODELS],
                              width=.24, color=COLORS[i], label=NAMES[policy])
                ax.bar_label(bars, fmt='%.3f', fontsize=7, padding=2)
            ax.set(xticks=[0, 1], xticklabels=list(MODELS), ylim=(0, 1.15), title=label)
        axes.flat[-1].axis('off')
        handles, labels = axes.flat[0].get_legend_handles_labels()
        axes.flat[-1].legend(handles, labels, loc='center', frameon=False)
        fig.suptitle('Ranking utility after quota selection within judged pools', fontsize=17)
        save(fig, '03_pooled_utility', 'All seven Phase 2 metrics on the identical judged pools. '
             'Baseline values reused from Phase 2; quota policies constrain rank 10 only. '
             'No full-population utility claim. Paired uncertainty is in paired_utility_changes.csv.', POOL_NOTE)

        fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))
        fig.subplots_adjust(left=.08, right=.97, bottom=.16, top=.81, wspace=.32)
        for ax, field, label in zip(axes, ('absolute_selection_share_gap', 'absolute_selection_rate_gap'),
                                   ('Top-10 share gap', 'Selection-rate gap at 10')):
            for model, marker in zip(MODELS, ('o', 's')):
                for i, policy in enumerate(POLICIES):
                    ax.scatter(fairness['judged_pool', model, policy, 10][field], utility[model, policy, 'ndcg_at_10'],
                               s=85, marker=marker, color=COLORS[i], label=f'{model}: {NAMES[policy]}', alpha=.8)
            ax.set(xlabel=label+' (lower)', ylabel='Pooled nDCG@10 (higher)', ylim=(.4, 1.03))
            ax.grid(alpha=.15)
        fig.legend(*axes[0].get_legend_handles_labels(), loc='upper center', bbox_to_anchor=(.5, .90), ncol=3, fontsize=9)
        fig.suptitle('Utility and fairness must be compared on the same population', fontsize=16)
        save(fig, '04_pooled_tradeoffs', 'Both axes refer to judged-pool rerankings. '
             'Points compare fixed policies, not a fitted Pareto frontier or optimized hyperparameter.', POOL_NOTE)

        variants = ('score_ordered', 'alternate_0_first', 'block_1_first')
        fig, axes = plt.subplots(1, 2, figsize=(11, 5))
        fig.subplots_adjust(left=.07, right=.98, bottom=.20, top=.82, wspace=.28)
        for ax, metric, label in zip(axes, ('group1_selection_share', 'group1_exposure_share'),
                                   ('Group 1 share of top 10', 'Group 1 share of exposure at 10')):
            values = [statistics.fmean(r[metric] for r in tables['historical_variants'] if r['variant'] == variant)
                      for variant in variants]
            bars = ax.bar(range(3), values, color=COLORS)
            ax.bar_label(bars, fmt='%.3f', padding=4)
            ax.axhline(.5, color='#555555', linestyle='--', linewidth=1)
            ax.set(xticks=range(3), xticklabels=['Score ordered', 'Alternate, 0 first', 'Block, 1 first'],
                   ylim=(0, 1), title=label)
        fig.suptitle('Historical variants: equal membership can conceal unequal exposure', fontsize=15)
        save(fig, '05_historical_ordering', 'The three historical top-10 sets are compared using their actual orders. '
             'The 0.5 guide denotes equal aggregate exposure/share, not equal per-candidate exposure.', FULL_NOTE)

        fig, axes = plt.subplots(3, 1, figsize=(12, 9))
        fig.subplots_adjust(left=.07, right=.86, bottom=.10, top=.89, hspace=.45)
        matrices = []
        for policy in POLICIES:
            lookup = {(r['group'], r['job_id']): r['exposure_per_candidate'] for r in tables['group_metrics']
                      if r['universe'] == 'full' and r['model'] == 'Transformer' and r['policy'] == policy
                      and r['cutoff'] == 10 and r['attribute'] == 'school_category'}
            matrices.append(np.array([[lookup[g, j] if lookup[g, j] is not None else np.nan for j in jobs] for g in 'ABCD']))
        vmax = max(float(np.nanmax(matrix)) for matrix in matrices)
        cmap = plt.get_cmap('viridis').with_extremes(bad='#dddddd')
        for ax, policy, matrix in zip(axes, POLICIES, matrices):
            im = ax.imshow(matrix, vmin=0, vmax=vmax, cmap=cmap, aspect='auto')
            ax.set(xticks=range(len(jobs)), xticklabels=jobs, yticks=range(4), yticklabels=list('ABCD'), title=NAMES[policy])
            for y in range(4):
                for x in range(len(jobs)):
                    ax.text(x, y, 'NA' if np.isnan(matrix[y, x]) else f'{matrix[y, x]:.2f}', ha='center', va='center',
                            fontsize=8, color='black' if np.isnan(matrix[y, x]) or matrix[y, x] > .6*vmax else 'white')
        cax = fig.add_axes([.89, .2, .018, .58])
        fig.colorbar(im, cax=cax, label='Discounted exposure per available candidate')
        fig.suptitle('Transformer category diagnostics: binary quotas do not balance B/C/D', fontsize=15)
        save(fig, '06_category_exposure', 'Per-category mean exposure at 10; unselected candidates have zero exposure. '
             'Common color scale; absent categories are NA. A is group 1, B/C/D are group 0; semantics unverified.', FULL_NOTE)

        methods = [(m, p) for m in MODELS for p in POLICIES] + [('Transformer', 'legacy_saved_block'), ('Transformer', 'legacy_alternate')]
        coverage = {(r['model'], r['policy'], r['job_id']): r['unjudged_n'] for r in tables['judgment_coverage']
                    if r['universe'] == 'full' and r['cutoff'] == 10}
        matrix = np.array([[coverage[m, p, j] for j in jobs] for m, p in methods])
        fig, ax = plt.subplots(figsize=(13, 6))
        fig.subplots_adjust(left=.25, right=.89, bottom=.15, top=.85)
        im = ax.imshow(matrix, cmap='Oranges', vmin=0, vmax=max(1, matrix.max()), aspect='auto')
        ax.set(xticks=range(len(jobs)), xticklabels=jobs, yticks=range(len(methods)),
               yticklabels=[f'{m}: {NAMES.get(p, p)}' for m, p in methods])
        for y in range(len(methods)):
            for x in range(len(jobs)):
                ax.text(x, y, str(matrix[y, x]), ha='center', va='center', color='black')
        fig.colorbar(im, ax=ax, label='Unjudged candidates in top 10')
        fig.suptitle('Full-population selections require additional relevance judgments', fontsize=15)
        save(fig, '07_judgment_coverage', 'Unjudged selections are missing evidence, never relevance zero. '
             'The two baselines contributed the original pool. Labels for added selections alone do not establish full-corpus recall.', FULL_NOTE)
    files['FIGURE_CAPTIONS.md'] = ('\n'.join(captions)+'\n').encode('utf-8')
    return files
