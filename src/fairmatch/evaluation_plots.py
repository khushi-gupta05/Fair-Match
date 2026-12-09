"""Publication-oriented Phase 2 figures; inputs are verified tables, not model calls."""

from __future__ import annotations

import io
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch
import numpy as np

MODELS = ("TF-IDF", "Transformer")
COLORS = ("#0072B2", "#D55E00")
LABEL_COLORS = ("#555555", "#E69F00", "#56B4E9", "#009E73")
FOOTER = "Judged pools only • Gemini-generated judgments reviewed by the researcher • 12 jobs, 197 pairs"


def make_figures(rows, per_job, macro, comparisons, ranked) -> dict[str, bytes]:
    files = {}
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42, "svg.fonttype": "none", "svg.hashsalt": "fairmatch-phase2-v1"}):
        def save(fig, name, caption):
            fig.text(.5, .012, FOOTER, ha="center", fontsize=9, color="#444444")
            for extension in ("png", "svg", "pdf"):
                stream = io.BytesIO()
                metadata = {"Creator": "FairMatch Phase 2"}
                if extension == "pdf":
                    metadata.update({"CreationDate": None, "ModDate": None})
                elif extension == "svg":
                    metadata["Date"] = None
                else:
                    metadata = {"Software": "FairMatch Phase 2"}
                fig.savefig(stream, format=extension, dpi=300, metadata=metadata, facecolor="white")
                files[f"figures/{name}.{extension}"] = stream.getvalue()
            plt.close(fig)
            captions.append(f"- **{name}:** {caption} Exported as PNG (300 dpi), editable SVG and vector PDF.")

        captions = ["# Figure captions and interpretation\n", "All figures use the same frozen judged pools. Labels and scores are unchanged; no independent-human-ground-truth claim is made.\n"]
        metrics = [r["metric"] for r in comparisons]
        labels = [r["display_name"] for r in comparisons]
        lookup = {(r["model"], r["metric"]): r for r in macro}
        jobs = sorted({r["job_id"] for r in rows})
        job_lookup = {(r["model"], r["job_id"]): r for r in per_job}

        fig, axes = plt.subplots(2, 4, figsize=(14, 7.8))
        fig.subplots_adjust(left=.06, right=.98, top=.87, bottom=.12, wspace=.35, hspace=.5)
        fig.suptitle("FairMatch: pooled ranking quality", fontsize=18, y=.97)
        fig.text(.5, .915, "Macro-averages across jobs; whiskers show descriptive 95% job-bootstrap intervals", ha="center", fontsize=11)
        for ax, metric, label in zip(axes.flat, metrics, labels):
            for x, (model, color) in enumerate(zip(MODELS, COLORS)):
                r = lookup[model, metric]
                if r["mean"] is None:
                    ax.text(x, .1, "NA", ha="center")
                    continue
                ax.bar(x, r["mean"], color=color, width=.62)
                ax.vlines(x, r["ci95_low"], r["ci95_high"], colors="#222222", linewidth=1.3)
                ax.hlines([r["ci95_low"], r["ci95_high"]], x-.09, x+.09, colors="#222222")
                ax.text(x, min(1.075, r["ci95_high"]+.035), f"{r['mean']:.4f}", ha="center", fontsize=10)
            ax.set(title=label, ylim=(0, 1.14), xticks=[0, 1], xticklabels=MODELS, yticks=[0, .25, .5, .75, 1])
            ax.grid(axis="y", alpha=.18)
            ax.set_axisbelow(True)
        axes.flat[-1].axis("off")
        axes.flat[-1].text(0, .9, "Evaluation scope\n\n• Same judged pool per job\n• Relevant: label ≥ 2\n• nDCG gain: 2ʳᵉˡ − 1\n• No unjudged-to-zero mapping\n• 10,000 paired resamples\n\nIntervals omit annotation\nand pooling uncertainty.", va="top", linespacing=1.6)
        save(fig, "01_macro_metrics", "All seven requested metrics, with equally weighted jobs. Recall and ideal DCG are pool-relative. A score of 1 in a binary metric is not evidence of perfect graded ranking.")

        fig, axes = plt.subplots(1, 2, figsize=(12, 7), sharey=True)
        fig.subplots_adjust(left=.1, right=.97, bottom=.16, top=.86, wspace=.15)
        fig.suptitle("Per-job graded ranking quality", fontsize=17, y=.96)
        for ax, metric in zip(axes, ("ndcg_at_5", "ndcg_at_10")):
            for y, job in enumerate(jobs):
                values = [job_lookup[model, job][metric] for model in MODELS]
                ax.plot(values, [y, y], color="#999999", linewidth=1)
                for value, color, marker in zip(values, COLORS, ("o", "D")):
                    ax.scatter(value, y, color=color, marker=marker, s=40, zorder=3)
            ax.set(xlim=(0, 1.04), xlabel="Pool-relative nDCG", title="nDCG@5" if metric.endswith("5") else "nDCG@10",
                   yticks=range(len(jobs)), yticklabels=jobs)
            ax.grid(axis="x", alpha=.18)
        axes[0].invert_yaxis()
        fig.legend([plt.Line2D([], [], marker=m, linestyle="", color=c) for m, c in zip(("o", "D"), COLORS)], MODELS,
                   loc="lower center", bbox_to_anchor=(.5, .06), ncol=2, frameon=False)
        save(fig, "02_per_job_ndcg", "Paired job-level nDCG. Lines connect the two models on the same judged pool; the axis begins at zero to retain scale context.")

        matrix = np.array([[job_lookup["Transformer", j][m] - job_lookup["TF-IDF", j][m]
                            if job_lookup["Transformer", j][m] is not None else np.nan for m in metrics] for j in jobs])
        bound = max(.01, float(np.nanmax(np.abs(matrix))))
        fig, ax = plt.subplots(figsize=(13, 7.6))
        fig.subplots_adjust(left=.1, right=.88, bottom=.2, top=.87)
        fig.suptitle("Per-job differences: Transformer − TF-IDF", fontsize=17, y=.96)
        im = ax.imshow(matrix, cmap="RdBu", vmin=-bound, vmax=bound, aspect="auto")
        ax.set(xticks=range(len(metrics)), xticklabels=["RR" if m == "reciprocal_rank" else label for m, label in zip(metrics, labels)],
               yticks=range(len(jobs)), yticklabels=jobs)
        plt.setp(ax.get_xticklabels(), rotation=25, ha="right")
        for y in range(len(jobs)):
            for x in range(len(metrics)):
                val = matrix[y, x]
                ax.text(x, y, "NA" if np.isnan(val) else f"{val:+.3f}", ha="center", va="center",
                        color="white" if abs(val) > .58*bound else "#222222", fontsize=9)
        fig.colorbar(im, ax=ax, fraction=.035, pad=.04, label="Metric difference (positive favors Transformer)")
        save(fig, "03_job_metric_differences", "Paired differences for all job/metric combinations. RR is per-job reciprocal rank, whose average is MRR. Values are absolute differences, not percentage improvements.")

        fig, ax = plt.subplots(figsize=(11, 7.2))
        fig.subplots_adjust(left=.1, right=.94, bottom=.17, top=.87)
        fig.suptitle("Judged-pool composition and label imbalance", fontsize=17, y=.96)
        left = np.zeros(len(jobs))
        for relevance, color in enumerate(LABEL_COLORS):
            counts = np.array([sum(r["job_id"] == j and int(r["human_relevance"]) == relevance for r in rows) for j in jobs])
            ax.barh(jobs, counts, left=left, color=color, label=f"Label {relevance}")
            for y, (start, count) in enumerate(zip(left, counts)):
                if count:
                    ax.text(start+count/2, y, str(count), ha="center", va="center", fontsize=10)
            left += counts
        for y, total in enumerate(left):
            ax.text(total+.2, y, f"n={int(total)}", va="center", fontsize=9)
        ax.set(xlim=(0, max(left)+2.5), xlabel="Number of judged candidates (not all 80 candidates per job)")
        ax.invert_yaxis()
        ax.legend(loc="upper center", bbox_to_anchor=(.5, -.1), ncol=4, frameon=False)
        save(fig, "04_pool_label_composition", "Pool sizes and original graded labels. There are no label-0 judgments; 191 of 197 meet the binary threshold. Seven job pools contain only binary positives, limiting binary metric discrimination.")

        max_size = max(Counter(r["job_id"] for r in rows).values())
        cmap = ListedColormap(LABEL_COLORS)
        cmap.set_bad("#EEEEEE")
        fig, axes = plt.subplots(2, 1, figsize=(13, 9.4), sharex=True)
        fig.subplots_adjust(left=.09, right=.87, bottom=.12, top=.89, hspace=.25)
        fig.suptitle("Original relevance labels along each judged-pool ranking", fontsize=17, y=.97)
        for ax, model in zip(axes, MODELS):
            matrix = np.full((len(jobs), max_size), np.nan)
            for r in ranked:
                if r["model"] == model:
                    matrix[jobs.index(r["job_id"]), r["pooled_rank"]-1] = int(r["human_relevance"])
            im = ax.imshow(np.ma.masked_invalid(matrix), cmap=cmap, norm=BoundaryNorm([-.5, .5, 1.5, 2.5, 3.5], 4), aspect="auto")
            ax.set(title=model, yticks=range(len(jobs)), yticklabels=jobs,
                   xticks=range(max_size), xticklabels=range(1, max_size+1))
            for k in (5, 10):
                ax.axvline(k-.5, color="black", linestyle="--", linewidth=1)
            for y in range(len(jobs)):
                for x in range(max_size):
                    if not np.isnan(matrix[y, x]):
                        ax.text(x, y, str(int(matrix[y, x])), ha="center", va="center", fontsize=8)
        axes[-1].set_xlabel("Rank within judged pool (dashed boundaries: K=5 and K=10)")
        cax = fig.add_axes([.9, .32, .018, .35])
        fig.colorbar(im, cax=cax, ticks=[0, 1, 2, 3], label="Relevance label")
        fig.legend(handles=[Patch(facecolor="#EEEEEE", label="Beyond this job's pool (not a label)")], loc="lower center", bbox_to_anchor=(.5, .045), frameon=False)
        save(fig, "05_ranked_relevance", "All judged positions for both models; original labels are shown in each cell. Gray trailing cells are outside a job's pool, never irrelevant/unjudged-as-zero candidates.")

        fig, ax = plt.subplots(figsize=(11, 6.5))
        fig.subplots_adjust(left=.22, right=.95, bottom=.18, top=.84)
        fig.suptitle("Paired differences with descriptive uncertainty", fontsize=17, y=.96)
        fig.text(.5, .895, "Transformer − TF-IDF; 95% percentile intervals from 10,000 paired job resamples", ha="center", fontsize=10)
        extent = .01
        for y, r in enumerate(comparisons):
            if r["transformer_minus_tfidf"] is None:
                continue
            extent = max(extent, abs(r["ci95_low"]), abs(r["ci95_high"]))
            ax.hlines(y, r["ci95_low"], r["ci95_high"], color="#0072B2", linewidth=2)
            ax.plot(r["transformer_minus_tfidf"], y, "o", color="#222222")
        ax.axvline(0, linestyle="--", color="#777777", linewidth=1)
        ax.set(yticks=range(len(labels)), yticklabels=labels, xlim=(-extent*1.15, extent*1.15),
               xlabel="Absolute metric difference; right favors Transformer")
        ax.invert_yaxis()
        ax.grid(axis="x", alpha=.2)
        save(fig, "06_paired_bootstrap", "Paired job-bootstrap differences. Resampling does not remove pooling bias or annotation error; no confirmatory significance or broader-population claim is made.")
        files["FIGURE_CAPTIONS.md"] = ("\n\n".join(captions) + "\n").encode("utf-8")
    return files
