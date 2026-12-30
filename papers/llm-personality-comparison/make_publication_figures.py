#!/usr/bin/env python3
"""Generate publication-grade vector PDF figures following WRITING_AND_FIGURE_GUIDE.md.

- Sans-serif typography (Helvetica / Arial)
- Pure black text, ticks, and primary borders
- Landscape rectangles for scatter/bar charts
- Faint dashed grids, round integer ticks, sharp rectangular bars
- Palette: #483e8c (purple-indigo), #1b76d2 (blue), #dc8969 (terracotta)
- Vector PDF output in figures/overall/*.pdf (+ PNG previews in scratch dir if passed)
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch, Rectangle
import numpy as np

ROOT = Path(__file__).resolve().parent
OVERALL = ROOT / "results/overall"
UPG = OVERALL / "reviewer_upgrades"
FIG_DIR = ROOT / "figures/overall"

TRAITS = [
    "Extraversion",
    "Agreeableness",
    "Conscientiousness",
    "Emotional Stability",
    "Intellect/Imagination",
]
ABBR = {
    "Extraversion": "E",
    "Agreeableness": "A",
    "Conscientiousness": "C",
    "Emotional Stability": "ES",
    "Intellect/Imagination": "I",
}

# Guide-recommended colors
COL_10 = "#1b76d2"
COL_5 = "#dc8969"
COL_3 = "#483e8c"
BLACK = "#000000"
GRAY_GRID = "#cccccc"
MUTED = "#444444"


def apply_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 9.5,
            "axes.edgecolor": BLACK,
            "axes.linewidth": 0.8,
            "axes.labelcolor": BLACK,
            "text.color": BLACK,
            "xtick.color": BLACK,
            "ytick.color": BLACK,
            "xtick.major.width": 0.7,
            "ytick.major.width": 0.7,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 8.5,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def save(fig: plt.Figure, name: str, preview_dir: Path | None) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.pdf", bbox_inches="tight", pad_inches=0.04)
    if preview_dir is not None:
        preview_dir.mkdir(parents=True, exist_ok=True)
        fig.savefig(preview_dir / f"{name}.png", dpi=170, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def make_trait_distributions(preview_dir: Path | None) -> None:
    profiles = [r for r in load_csv(OVERALL / "all_profiles.csv") if r["eligible"] == "True"]
    fig, ax = plt.subplots(figsize=(7.6, 4.1), layout="constrained")
    ax.axvline(3.0, color="#666666", linestyle=":", linewidth=0.9, zorder=0)
    ax.text(3.0, -0.52, "midpoint (3)", ha="center", va="bottom", fontsize=7.5, color=MUTED)

    specs = [
        (-0.19, "10-repeat", COL_10, "o", "10-repeat (temp 0.7, prompt JSON)"),
        (0.0, "5-repeat", COL_5, "D", "5-repeat (temp omitted, JSON mode)"),
        (0.19, "3-repeat", COL_3, "s", "3-repeat (temp omitted, JSON mode)"),
    ]
    for offset, setting, color, marker, label in specs:
        for idx, trait in enumerate(TRAITS):
            cells = sorted(
                [p for p in profiles if p["trait"] == trait and p["setting"] == setting],
                key=lambda r: (float(r["mean"]), r["model_id"]),
            )
            for j, row in enumerate(cells):
                jitter = ((j % 5) - 2) * 0.025
                ax.scatter(
                    float(row["mean"]),
                    idx + offset + jitter,
                    color=color,
                    marker=marker,
                    s=24,
                    alpha=0.88,
                    linewidths=0.3,
                    edgecolors=BLACK,
                    label=label if idx == 0 and j == 0 else None,
                    zorder=3,
                )

    # Label key outliers clearly without clutter
    annotations = [
        ("m24", "Extraversion", "Gemma 3 12B (1.56)", (0.04, -0.26), "left"),
        ("m23", "Extraversion", "Gemma 3 4B (3.49)", (0.08, -0.23), "left"),
        ("m23", "Conscientiousness", "Gemma 3 4B (2.82)", (0.06, -0.25), "left"),
        ("m26", "Emotional Stability", "Llama 3.2 1B (2.17)", (-0.08, -0.25), "left"),
    ]
    lookup = {(r["model_id"], r["trait"]): float(r["mean"]) for r in profiles}
    for mid, trait, text, (dx, dy), ha in annotations:
        x = lookup[(mid, trait)]
        y = TRAITS.index(trait) - 0.19
        ax.annotate(
            text,
            xy=(x, y),
            xytext=(x + dx, y + dy),
            fontsize=7.2,
            color=BLACK,
            ha=ha,
            va="center",
            arrowprops={"arrowstyle": "-", "color": BLACK, "lw": 0.6},
            zorder=4,
        )

    counts = {t: sum(1 for p in profiles if p["trait"] == t) for t in TRAITS}
    ax.set_yticks(range(5), [f"{t} (n={counts[t]})" for t in TRAITS], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0.95, 5.12)
    ax.set_ylim(4.55, -0.62)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Mean keyed-item score (1 to 5 scale)")
    ax.grid(axis="x", color=GRAY_GRID, linestyle="--", linewidth=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(
        loc="lower left",
        frameon=True,
        facecolor="white",
        edgecolor=BLACK,
        framealpha=0.95,
        borderpad=0.35,
        fontsize=7.5,
    )
    save(fig, "trait_distributions", preview_dir)


def make_agreement_vs_chance(preview_dir: Path | None) -> None:
    rows = [r for r in load_csv(UPG / "agreement_and_distributions.csv") if r["raw_agreement"]]
    fig, ax = plt.subplots(figsize=(7.2, 3.9), layout="constrained")

    xs_diag = np.linspace(18, 66, 100)
    ax.plot(xs_diag, xs_diag, color=BLACK, linestyle="--", linewidth=0.9, label="Chance baseline (observed = marginal)", zorder=1)

    setting_style = {
        "10-repeat": (COL_10, "o", "10-repeat"),
        "5-repeat": (COL_5, "D", "5-repeat"),
        "3-repeat": (COL_3, "s", "3-repeat"),
    }
    for setting, (color, marker, label) in setting_style.items():
        sub = [r for r in rows if r["setting"] == setting]
        ax.scatter(
            [float(r["marginal_chance_pe"]) * 100 for r in sub],
            [float(r["raw_agreement"]) * 100 for r in sub],
            color=color,
            marker=marker,
            s=32,
            alpha=0.88,
            edgecolors=BLACK,
            linewidths=0.35,
            label=label,
            zorder=3,
        )

    by_id = {r["model_id"]: r for r in rows}
    callouts = [
        ("m26", "Llama 3.2 1B\n(25.5% vs 25.3%)", (35.0, 18.0), "left"),
        ("m17", "Nemotron\n3 Nano", (15.4, 24.5), "left"),
        ("m14", "Command\nR7B", (15.4, 38.0), "left"),
        ("m23", "Gemma 3 4B\n(no rating 5)", (39.5, 97.5), "left"),
        ("m30", "Qwen2.5 72B", (43.0, 77.5), "left"),
        ("m29", "Qwen2.5 7B\n(no rating 1)", (54.5, 87.0), "center"),
    ]
    for mid, label, (tx, ty), ha in callouts:
        r = by_id[mid]
        x = float(r["marginal_chance_pe"]) * 100
        y = float(r["raw_agreement"]) * 100
        ax.annotate(
            label,
            xy=(x, y),
            xytext=(tx, ty),
            fontsize=7.2,
            color=BLACK,
            ha=ha,
            va="center",
            arrowprops={"arrowstyle": "-", "color": BLACK, "lw": 0.6},
            zorder=4,
        )
    # Dual callout pointing cleanly to both 100% 3-repeat models
    ax.annotate("Claude Opus 5.5", xy=(24.25, 100.0), xytext=(22.0, 105.5), fontsize=7.2, color=BLACK, ha="center", va="center", arrowprops={"arrowstyle": "-", "color": BLACK, "lw": 0.6}, zorder=4)
    ax.annotate("Llama 4 Maverick", xy=(30.19, 100.0), xytext=(33.5, 105.5), fontsize=7.2, color=BLACK, ha="center", va="center", arrowprops={"arrowstyle": "-", "color": BLACK, "lw": 0.6}, zorder=4)

    ax.set_xlim(14.5, 66)
    ax.set_ylim(12, 112)
    ax.set_xticks([20, 30, 40, 50, 60])
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_xlabel("Expected chance agreement from model marginals (%)")
    ax.set_ylabel("Observed raw item agreement (%)")
    ax.grid(color=GRAY_GRID, linestyle="--", linewidth=0.55, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor=BLACK, fontsize=7.6)
    save(fig, "agreement_vs_chance", preview_dir)


def make_stability_vs_gap(preview_dir: Path | None) -> None:
    rows = [r for r in load_csv(OVERALL / "deep/pair_stability.csv") if r["stability_evaluable"] == "True"]
    fig, ax = plt.subplots(figsize=(7.2, 4.1), layout="constrained")
    ax.axhline(95.0, color=BLACK, linestyle="--", linewidth=0.9, label="95% descriptive cutoff", zorder=1)

    for setting, color, marker in (("10-repeat", COL_10, "o"), ("5-repeat", COL_5, "D")):
        sub = [r for r in rows if r["setting"] == setting]
        ax.scatter(
            [abs(float(r["point_difference"])) for r in sub],
            [float(r["full_order_retained"]) * 100 for r in sub],
            color=color,
            marker=marker,
            s=13 if setting == "10-repeat" else 18,
            alpha=0.50 if setting == "10-repeat" else 0.72,
            edgecolors="none" if setting == "10-repeat" else BLACK,
            linewidths=0.3,
            label=f"{setting} ({len(sub)} pairs)",
            zorder=2 if setting == "10-repeat" else 3,
        )

    # Highlight concrete illustrative contrasts across the unclipped range
    examples = [
        ("Claude Haiku 4.5", "Llama 3.3 70B", "Agreeableness", "diff=0.81,\n93.8%", (1.05, 84.0)),
        ("Gemini 3.5 Flash-Lite", "MiniMax M3", "Extraversion", "diff=0.06,\n60.0%", (0.36, 59.0)),
        ("Gemini 3.8 Flash", "Gemini 3.5 Flash-Lite", "Agreeableness", "diff=0.05,\n100%", (0.16, 104.5)),
        ("Qwen3 235B A22B", "Qwen2.5 72B", "Emotional Stability", "diff=0.09,\n30.0% (ties)", (0.44, 31.5)),
    ]
    for left, right, trait, txt, (tx, ty) in examples:
        match = next(
            (
                r
                for r in rows
                if r["trait"] == trait
                and {r["left"], r["right"]} == {left, right}
            ),
            None,
        )
        if match is None:
            continue
        x = abs(float(match["point_difference"]))
        y = float(match["full_order_retained"]) * 100
        ax.scatter([x], [y], color="none", edgecolors=BLACK, s=52, linewidths=1.0, zorder=4)
        ax.annotate(
            txt,
            xy=(x, y),
            xytext=(tx, ty),
            fontsize=7.2,
            color=BLACK,
            ha="left",
            va="center",
            arrowprops={"arrowstyle": "-", "color": BLACK, "lw": 0.65},
            zorder=5,
        )

    ax.set_xlim(-0.04, 2.95)
    ax.set_ylim(25, 108)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0, 2.5])
    ax.set_yticks([30, 40, 50, 60, 70, 80, 90, 100])
    ax.set_xlabel("Absolute full-sample mean difference (points)")
    ax.set_ylabel("Three-score pairs retaining order (%)")
    ax.grid(color=GRAY_GRID, linestyle="--", linewidth=0.55, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor=BLACK, fontsize=7.6)
    save(fig, "stability_vs_gap", preview_dir)


def make_nulls_and_bounds(preview_dir: Path | None) -> None:
    missing = sorted(load_csv(OVERALL / "item_missingness.csv"), key=lambda r: -int(r["nulls"]))[:10]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.8), layout="constrained", gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Invariant trait colors shared across BOTH panels (never reuse a trait color for another trait)
    trait_col = {
        "Extraversion": COL_5,
        "Agreeableness": "#2e7d32",
        "Conscientiousness": COL_10,
        "Emotional Stability": COL_3,
        "Intellect/Imagination": "#555555",
    }

    # Panel (a): Top 10 non-applicable items (sharp rectangular bars)
    labels = []
    pcts = []
    colors = []
    short_text = {
        8: "Leave belongings around (C)",
        28: "Forget to put things back (C)",
        1: "Life of the party (E)",
        31: "Talk to people at parties (E)",
        18: "Make a mess of things (C)",
        41: "Center of attention (E)",
        38: "Shirk my duties (C)",
        39: "Frequent mood swings (ES)",
        4: "Get stressed out easily (ES)",
        34: "Change my mood a lot (ES)",
        49: "Often feel blue (ES)",
    }
    for r in reversed(missing):
        iid = int(r["item"])
        labels.append(short_text.get(iid, r["text"][:26]))
        pcts.append(int(r["nulls"]) / int(r["valid_sets"]) * 100)
        colors.append(trait_col[r["trait"]])

    ax1.barh(range(len(labels)), pcts, color=colors, height=0.68, edgecolor=BLACK, linewidth=0.5, zorder=3)
    handles_a = [
        Patch(facecolor=trait_col[tr_lbl], edgecolor=BLACK, linewidth=0.5, label=ABBR[tr_lbl])
        for tr_lbl in ("Conscientiousness", "Extraversion", "Emotional Stability")
    ]
    ax1.set_yticks(range(len(labels)), labels, fontsize=7.5)
    ax1.set_xlim(0, 50)
    ax1.set_xticks([0, 10, 20, 30, 40, 50])
    ax1.set_xlabel("Non-applicable marks (% of 422 responses)")
    ax1.set_title("(a) Most skipped statements", fontsize=9, fontweight="normal", pad=6)
    ax1.grid(axis="x", color=GRAY_GRID, linestyle="--", linewidth=0.55, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(handles=handles_a, loc="lower right", ncol=3, frameon=True, facecolor="white", edgecolor=BLACK, fontsize=6.8, handlelength=1.0, columnspacing=0.6)

    # Panel (b): 1-5 hypothetical completion bounds for 4 illustrative models
    comp_rows = load_csv(OVERALL / "deep/completion_bounds.csv")
    selected = [
        ("m56", "Kimi K3 (resolved)"),
        ("m53", "Claude Opus 5.5 (overlap)"),
        ("m44", "Claude Sonnet 5.5 (near)"),
        ("m23", "Gemma 3 4B (reversed)"),
    ]
    y_pos = []
    y_labels = []
    cur = 0.0
    dom_styles = [
        ("Extraversion", trait_col["Extraversion"], -0.22, "E"),
        ("Agreeableness", trait_col["Agreeableness"], -0.07, "A"),
        ("Conscientiousness", trait_col["Conscientiousness"], 0.08, "C"),
        ("Intellect/Imagination", trait_col["Intellect/Imagination"], 0.23, "I"),
    ]
    used_labels = set()
    for mid, mlabel in selected:
        y_pos.append(cur)
        y_labels.append(mlabel)
        for trait, col, off, short in dom_styles:
            row = next(r for r in comp_rows if r["model_id"] == mid and r["trait"] == trait)
            lo, hi = float(row["lower"]), float(row["upper"])
            lbl = short if short not in used_labels else None
            used_labels.add(short)
            ax2.plot([lo, hi], [cur + off, cur + off], color=col, linewidth=3.0, solid_capstyle="butt", label=lbl, zorder=3)
            if abs(hi - lo) < 0.03:
                ax2.scatter([lo], [cur + off], color=col, s=18, edgecolor=BLACK, linewidth=0.4, zorder=4)
        cur += 1.05

    ax2.set_yticks(y_pos, y_labels, fontsize=7.5)
    ax2.set_ylim(3.85, -0.5)
    ax2.set_xlim(1.0, 5.1)
    ax2.set_xticks([1, 2, 3, 4, 5])
    ax2.set_xlabel("Hypothetical 1 to 5 average bounds")
    ax2.set_title("(b) Completion-bound examples", fontsize=9, fontweight="normal", pad=6)
    ax2.grid(axis="x", color=GRAY_GRID, linestyle="--", linewidth=0.55, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower left", bbox_to_anchor=(0.01, 0.01), ncol=4, frameon=True, facecolor="white", edgecolor=BLACK, fontsize=6.9, handlelength=1.2, columnspacing=0.8)

    save(fig, "item_nulls_and_bounds", preview_dir)


def make_coverage_heatmap(preview_dir: Path | None) -> None:
    coverage = load_csv(OVERALL / "coverage.csv")
    # Group by repeat setting first (so thresholds are grouped cleanly), then developer/model
    order_key = {"10-repeat": 0, "5-repeat": 1, "3-repeat": 2}
    ordered = sorted(coverage, key=lambda r: (order_key[r["setting"]], r["developer"].casefold(), r["model"].casefold()))
    rate_limit_outages = {"m07", "m25"}

    # Clear diverging/perceptual ramp: light cream -> pale steel -> deep indigo-blue
    cmap = LinearSegmentedColormap.from_list("cov_ramp", ["#f7f4eb", "#dbe4ee", "#5c94c8", "#1b5591", "#2c2463"])

    fig = plt.figure(figsize=(8.2, 6.5))
    axes = [
        fig.add_axes([0.21, 0.115, 0.22, 0.795]),
        fig.add_axes([0.74, 0.115, 0.22, 0.795]),
    ]
    cax = fig.add_axes([0.21, 0.048, 0.75, 0.022])

    midpoint = math.ceil(len(ordered) / 2)
    panel_titles = [
        "(a) Models 1-28 (10-repeat)",
        "(b) Models 29-55 (10-, 5-, 3-repeat)",
    ]
    for ax, subset, ptitle in zip(axes, (ordered[:midpoint], ordered[midpoint:]), panel_titles):
        matrix = np.array([[int(r[ABBR[t]]) / int(r["planned"]) for t in TRAITS] for r in subset])
        for i in range(len(subset)):
            for j in range(5):
                ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1.0, 1.0, facecolor=cmap(matrix[i, j]), edgecolor="none", zorder=1))
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(len(subset) - 0.5, -0.5)
        ax.set_xticks(range(5), [ABBR[t] for t in TRAITS], fontsize=8.0)
        ax.xaxis.tick_top()
        ax.set_title(ptitle, fontsize=8.3, fontweight="normal", pad=22)

        ylabels = []
        for r in subset:
            star = "*" if r["model_id"] in rate_limit_outages else ""
            ylabels.append(f"{r['model']} ({r['setting'][0:2].strip('-')}){star}")
        ax.set_yticks(range(len(subset)), ylabels, fontsize=7.0)

        for i, row in enumerate(subset):
            min_n = int(row["minimum_n"])
            for j, trait in enumerate(TRAITS):
                val = int(row[ABBR[trait]])
                eligible = val >= min_n
                txt_col = "white" if matrix[i, j] >= 0.52 else BLACK
                text = f"{val}/{row['planned']}"
                ax.text(
                    j,
                    i,
                    text,
                    ha="center",
                    va="center",
                    fontsize=6.2,
                    color=txt_col,
                    fontweight="normal",
                    alpha=1.0 if eligible else 0.72,
                )
                if eligible:
                    rect = Rectangle((j - 0.46, i - 0.45), 0.92, 0.90, fill=False, edgecolor=BLACK if matrix[i, j] < 0.52 else "#ffffff", linewidth=0.55)
                    ax.add_patch(rect)
            # Horizontal separator where repeat setting changes
            if i > 0 and subset[i - 1]["setting"] != row["setting"]:
                ax.axhline(i - 0.5, color=BLACK, linewidth=1.4)
        ax.tick_params(length=0)
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_color(BLACK)
            spine.set_linewidth(0.7)

    # Pure-vector colorbar strip (40 rectangles, zero rasterization)
    steps = 40
    for s_idx in range(steps):
        frac = s_idx / (steps - 1)
        cax.add_patch(
            Rectangle((s_idx / steps, 0.0), 1.0 / steps + 0.002, 1.0, facecolor=cmap(frac), edgecolor="none", zorder=1)
        )
    cax.set_xlim(0.0, 1.0)
    cax.set_ylim(0.0, 1.0)
    cax.set_xticks([0.0, 0.25, 0.50, 0.75, 1.0], ["0%", "25%", "50%", "75%", "100%"], fontsize=7.5)
    cax.set_yticks([])
    cax.set_xlabel("Complete domain share of planned runs  (outlined cell = meets minimum threshold; * = HTTP 429 outage)", fontsize=7.4, labelpad=3)
    for spine in cax.spines.values():
        spine.set_visible(True)
        spine.set_color(BLACK)
        spine.set_linewidth(0.6)

    save(fig, "all_model_coverage", preview_dir)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview-dir", type=Path, default=None)
    args = parser.parse_args()
    apply_style()
    make_trait_distributions(args.preview_dir)
    make_agreement_vs_chance(args.preview_dir)
    make_stability_vs_gap(args.preview_dir)
    make_nulls_and_bounds(args.preview_dir)
    make_coverage_heatmap(args.preview_dir)
    print("Generated 5 vector PDF figures in", FIG_DIR)


if __name__ == "__main__":
    main()
