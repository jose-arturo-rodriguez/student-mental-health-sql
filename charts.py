"""
Charts for "Does Studying Abroad Affect Mental Health?"

Usage
-----
    python charts.py                      # summary charts from the SQL results
    python charts.py --csv students.csv   # also distribution charts + data checks

Without --csv, the script draws four charts from the aggregated results of
analysis.sql (the same numbers shown in findings.md). The raw dataset lives in
DataCamp and is not part of this repository.

With --csv, it also loads a CSV export of the `students` table (columns
inter_dom, stay, todep, tosc, toas), prints a data-quality report (blank rows,
out-of-range scores, IQR outlier flags, Spearman correlations) and draws
histograms, box plots and scatter plots.

Charts are saved as PNG files in the charts/ folder.
"""

import argparse
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

OUT = Path(__file__).parent / "charts"

# Colors: international = blue, domestic = orange, small/unreliable groups = gray
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#b5b5b5"
TEXT, TEXT_2, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 10,
    "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT_2,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.titlecolor": TEXT,
    "xtick.color": TEXT_2,
    "ytick.color": TEXT_2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 110,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
})

# Each scale: (column, short name, long name, min, max, direction note)
SCALES = [
    ("todep", "PHQ-9", "Depression", 0, 27, "higher = more symptoms"),
    ("tosc", "SCS", "Social connectedness", 8, 48, "higher = more connected"),
    ("toas", "ASISS", "Acculturative stress", 36, 180, "higher = more stress"),
]

# ---------------------------------------------------------------------------
# Aggregated results from analysis.sql (see findings.md)
# ---------------------------------------------------------------------------
GROUPS = {  # Query 2
    "International": {"n": 201, "todep": 8.04, "tosc": 37.42, "toas": 75.56},
    "Domestic": {"n": 67, "todep": 8.61, "tosc": 37.64, "toas": 62.84},
}
STAY_GROUPS = {  # Query 3
    "1 year": {"n": 95, "todep": 7.48, "tosc": 38.11, "toas": 72.80},
    "2-3 years": {"n": 85, "todep": 8.72, "tosc": 37.11, "toas": 77.85},
    "4+ years": {"n": 21, "todep": 7.86, "tosc": 35.57, "toas": 78.81},
}
STAY_YEARS = {1: 95, 2: 39, 3: 46, 4: 14, 5: 1, 6: 3, 7: 1, 8: 1, 10: 1}  # Query 4
CORRELATIONS = {  # Query 5
    "Depression vs.\nsocial connectedness": -0.54,
    "Depression vs.\nacculturative stress": 0.41,
}


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    path = OUT / name
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    print(f"saved {path}")


def scale_axis(ax, lo, hi, axis="x"):
    """Show the full possible range of the test, so small gaps aren't exaggerated."""
    (ax.set_xlim if axis == "x" else ax.set_ylim)(lo, hi)
    ax.grid(axis=axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
# Summary charts (no raw data needed)
# ---------------------------------------------------------------------------
def chart_groups():
    fig, axes = plt.subplots(1, 3, figsize=(12, 2.8))
    names = list(GROUPS)[::-1]  # International on top
    colors = [ORANGE, BLUE]
    for ax, (col, short, long_, lo, hi, note) in zip(axes, SCALES):
        vals = [GROUPS[g][col] for g in names]
        ax.barh(names, [v - lo for v in vals], left=lo, color=colors, height=0.55)
        for i, v in enumerate(vals):
            ax.text(v + (hi - lo) * 0.015, i, f"{v:.2f}", va="center", color=TEXT)
        scale_axis(ax, lo, hi)
        ax.set_title(f"{long_} ({short})", loc="left")
        ax.set_xlabel(f"Average points ({lo}-{hi}), {note}", fontsize=9)
        ax.tick_params(axis="y", length=0)
    for ax in axes[1:]:
        ax.set_yticklabels([])
    fig.suptitle("International vs. domestic students (201 vs. 67)",
                 x=0.01, ha="left", fontweight="bold", y=1.0)
    fig.tight_layout()
    save(fig, "1_international_vs_domestic.png")


def chart_stay_groups():
    labels = list(STAY_GROUPS)
    xlabels = [f"{k}\n(n={STAY_GROUPS[k]['n']})" for k in labels]
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.2))
    for ax, (col, short, long_, lo, hi, note) in zip(axes, SCALES):
        vals = [STAY_GROUPS[k][col] for k in labels]
        ax.plot(xlabels, vals, color=BLUE, linewidth=2, marker="o", markersize=8)
        for x, v in zip(xlabels, vals):
            ax.annotate(f"{v:.2f}", (x, v), textcoords="offset points",
                        xytext=(0, 9), ha="center", color=TEXT)
        scale_axis(ax, lo, hi, axis="y")
        ax.set_title(f"{long_} ({short})", loc="left")
        ax.set_ylabel(f"Average points ({lo}-{hi})")
        ax.margins(x=0.15)
    fig.suptitle("International students by length of stay",
                 x=0.01, ha="left", fontweight="bold", y=1.0)
    fig.tight_layout()
    save(fig, "2_length_of_stay.png")


def chart_stay_counts():
    years = sorted(STAY_YEARS)
    counts = [STAY_YEARS[y] for y in years]
    colors = [BLUE if c >= 10 else GRAY for c in counts]
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.bar([str(y) for y in years], counts, color=colors, width=0.7)
    for i, c in enumerate(counts):
        ax.text(i, c + 1.5, str(c), ha="center", color=TEXT)
    ax.set_ylim(0, max(counts) * 1.15)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_xlabel("Length of stay (years)")
    ax.set_ylabel("International students")
    ax.set_title("How many students are behind each year-by-year average",
                 loc="left")
    ax.text(0.99, 0.95, "Gray = 3 students or fewer:\naverages not reliable",
            transform=ax.transAxes, ha="right", va="top", color=TEXT_2)
    save(fig, "3_students_per_year_of_stay.png")


def chart_correlations():
    labels = list(CORRELATIONS)
    vals = [CORRELATIONS[k] for k in labels]
    fig, ax = plt.subplots(figsize=(7, 2.4))
    ax.barh(labels[::-1], vals[::-1], color=BLUE, height=0.5)
    for i, v in enumerate(vals[::-1]):
        ax.text(v + (0.03 if v > 0 else -0.03), i, f"r = {v:+.2f}", va="center",
                ha="left" if v > 0 else "right", color=TEXT)
    ax.axvline(0, color=TEXT_2, linewidth=1)
    ax.set_xlim(-1, 1)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Pearson correlation (r), from -1 to +1")
    ax.set_title("What goes with depression? (international students, n=201)",
                 loc="left")
    save(fig, "4_correlations.png")


# ---------------------------------------------------------------------------
# Raw-data checks and charts (need a CSV export of the students table)
# ---------------------------------------------------------------------------
def load_csv(path):
    import pandas as pd
    df = pd.read_csv(path, dtype={"inter_dom": str})
    df["inter_dom"] = df["inter_dom"].fillna("").str.strip()
    for col, *_ in SCALES:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["stay"] = pd.to_numeric(df["stay"], errors="coerce")
    return df


def quality_report(df):
    print("\n=== Data-quality report ===")
    blank = df["inter_dom"] == ""
    print(f"Rows: {len(df)}  |  blank inter_dom: {blank.sum()}")
    df = df[~blank]
    for col, short, long_, lo, hi, _ in SCALES:
        s = df[col]
        out_of_range = ((s < lo) | (s > hi)).sum()
        q1, q3 = s.quantile([0.25, 0.75])
        iqr = q3 - q1
        flagged = ((s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr)).sum()
        print(f"{short:6} missing={s.isna().sum():3}  min={s.min():6.1f}  "
              f"max={s.max():6.1f}  median={s.median():6.1f}  "
              f"out of {lo}-{hi} range={out_of_range}  IQR flags={flagged}")
    inter = df[df["inter_dom"] == "Inter"]
    for col in ("tosc", "toas"):
        p = inter["todep"].corr(inter[col])
        s = inter["todep"].rank().corr(inter[col].rank())  # Spearman
        print(f"todep vs {col}: Pearson r={p:.2f}  Spearman rho={s:.2f}")
    print("Out-of-range values are data errors. IQR flags are only a prompt to\n"
          "look at a value, not a reason to delete it (see findings.md).\n")
    return df


def chart_distributions(df):
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.2))
    for ax, (col, short, long_, lo, hi, _) in zip(axes, SCALES):
        bins = range(lo, hi + 2, max(1, (hi - lo) // 20))
        for name, code, color in (("International", "Inter", BLUE),
                                  ("Domestic", "Dom", ORANGE)):
            data = df.loc[df["inter_dom"] == code, col].dropna()
            ax.hist(data, bins=bins, density=True, histtype="step",
                    linewidth=2, color=color, label=name)
        scale_axis(ax, lo, hi)
        ax.set_title(f"{long_} ({short})", loc="left")
        ax.set_xlabel(f"Score ({lo}-{hi})")
        ax.set_yticks([])
    axes[0].legend(frameon=False)
    fig.suptitle("Score distributions (share of each group)",
                 x=0.01, ha="left", fontweight="bold", y=1.0)
    fig.tight_layout()
    save(fig, "5_distributions.png")


# Matplotlib 3.10+ uses orientation=, older versions use vert=
_MPL = tuple(int(x) for x in matplotlib.__version__.split(".")[:2])
HORIZONTAL = {"orientation": "horizontal"} if _MPL >= (3, 10) else {"vert": False}


def chart_boxplots(df):
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.2))
    for ax, (col, short, long_, lo, hi, _) in zip(axes, SCALES):
        data = [df.loc[df["inter_dom"] == c, col].dropna() for c in ("Dom", "Inter")]  # International on top
        bp = ax.boxplot(data, widths=0.5, patch_artist=True, **HORIZONTAL,
                        medianprops={"color": TEXT, "linewidth": 2},
                        flierprops={"marker": "o", "markersize": 5,
                                    "markerfacecolor": "white"})
        for patch, color in zip(bp["boxes"], (ORANGE, BLUE)):
            patch.set_facecolor(color)
            patch.set_alpha(0.6)
        ax.set_yticks([1, 2], ["Domestic", "International"])
        scale_axis(ax, lo, hi)
        ax.set_title(f"{long_} ({short})", loc="left")
        ax.set_xlabel(f"Score ({lo}-{hi})")
    for ax in axes[1:]:
        ax.set_yticklabels([])
    fig.suptitle("Box plots: circles are values the 1.5 x IQR rule would flag",
                 x=0.01, ha="left", fontweight="bold", y=1.0)
    fig.tight_layout()
    save(fig, "6_boxplots.png")


def chart_scatter(df):
    inter = df[df["inter_dom"] == "Inter"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    for ax, (col, short, long_, lo, hi, _) in zip(axes, SCALES[1:]):
        ax.scatter(inter[col], inter["todep"], s=28, color=BLUE, alpha=0.55,
                   edgecolor="white", linewidth=0.8)
        r = inter["todep"].corr(inter[col])
        ax.set_title(f"Depression vs. {long_.lower()} (r = {r:+.2f})", loc="left")
        ax.set_xlabel(f"{short} score ({lo}-{hi})")
        ax.set_ylabel("PHQ-9 score (0-27)")
        pad = (hi - lo) * 0.02  # keep dots at the scale edges fully visible
        ax.set_xlim(lo - pad, hi + pad)
        ax.set_ylim(-0.6, 27.6)
        ax.grid(color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
    fig.suptitle("International students, one dot per student",
                 x=0.01, ha="left", fontweight="bold", y=1.0)
    fig.tight_layout()
    save(fig, "7_scatter.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--csv", help="CSV export of the students table")
    args = parser.parse_args()

    chart_groups()
    chart_stay_groups()
    chart_stay_counts()
    chart_correlations()

    if args.csv:
        df = quality_report(load_csv(args.csv))
        chart_distributions(df)
        chart_boxplots(df)
        chart_scatter(df)


if __name__ == "__main__":
    main()
