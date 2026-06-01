"""
Chart generation for the maturity assessment results.
Uses matplotlib for both radar and bar charts (compatible with PDF export).
"""

import math
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

from questions import KEY_FACTORS, MATURITY_LEVELS


_KF_SHORT = {kf_id: kf_id for kf_id in KEY_FACTORS}
_KF_LABELS = [
    f"{kf_id}\n{KEY_FACTORS[kf_id]['name']}" for kf_id in KEY_FACTORS
]


def _kf_colors(kf_scores: dict) -> list:
    colors = []
    for kf_id in KEY_FACTORS:
        score = kf_scores.get(kf_id, 0)
        level = 1
        for lv, data in MATURITY_LEVELS.items():
            lo, hi = data["range"]
            if lo <= score <= hi:
                level = lv
                break
        colors.append(MATURITY_LEVELS[level]["color"])
    return colors


def radar_chart(kf_scores: dict) -> plt.Figure:
    labels = list(KEY_FACTORS.keys())
    N = len(labels)
    values = [kf_scores.get(kf_id, 0) for kf_id in labels]
    values_closed = values + [values[0]]

    angles = [n / float(N) * 2 * math.pi for n in range(N)]
    angles_closed = angles + [angles[0]]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor("#0f1117")
    ax.set_facecolor("#1a1d27")

    # Draw level rings
    for lv in range(1, 6):
        ax.plot(
            angles_closed,
            [lv] * (N + 1),
            color="#333355",
            linewidth=0.6,
            linestyle="--",
            zorder=1,
        )

    ax.plot(angles_closed, values_closed, color="#00b4d8", linewidth=2, zorder=3)
    ax.fill(angles_closed, values_closed, color="#00b4d8", alpha=0.25, zorder=2)

    # Axis labels
    ax.set_xticks(angles)
    ax.set_xticklabels(labels, color="white", fontsize=11, fontweight="bold")
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], color="#aaaaaa", fontsize=8)
    ax.set_ylim(0, 5)

    # Gridlines
    ax.grid(color="#444466", linewidth=0.5)
    ax.spines["polar"].set_color("#444466")

    # Value dots
    for angle, value in zip(angles, values):
        ax.scatter(angle, value, color="#00b4d8", s=50, zorder=5)
        ax.annotate(
            f"{value:.1f}",
            xy=(angle, value),
            xytext=(angle, value + 0.25),
            color="white",
            fontsize=8,
            ha="center",
        )

    ax.set_title(
        "Key Factor Scores", color="white", fontsize=13, fontweight="bold", pad=18
    )

    plt.tight_layout()
    return fig


def bar_chart(kf_scores: dict) -> plt.Figure:
    kf_ids = list(KEY_FACTORS.keys())
    kf_names = [KEY_FACTORS[k]["name"] for k in kf_ids]
    values = [kf_scores.get(k, 0) for k in kf_ids]
    colors = _kf_colors(kf_scores)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    fig.patch.set_facecolor("#0f1117")
    ax.set_facecolor("#1a1d27")

    bars = ax.barh(kf_ids, values, color=colors, height=0.55, zorder=3)

    # Reference lines
    for x in [1, 2, 3, 4, 5]:
        ax.axvline(x, color="#333355", linewidth=0.7, linestyle="--", zorder=1)

    ax.set_xlim(0, 5.4)
    ax.set_xlabel("Score (1–5)", color="#cccccc", fontsize=10)
    ax.set_title("Score per Key Factor", color="white", fontsize=13, fontweight="bold")
    ax.tick_params(colors="white")
    ax.spines[:].set_color("#444466")

    # Value labels on bars
    for bar, val in zip(bars, values):
        ax.text(
            val + 0.05,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.2f}",
            va="center",
            color="white",
            fontsize=9,
        )

    # Legend for maturity level colours
    patches = [
        mpatches.Patch(color=MATURITY_LEVELS[lv]["color"], label=MATURITY_LEVELS[lv]["label"])
        for lv in MATURITY_LEVELS
    ]
    ax.legend(
        handles=patches,
        loc="lower right",
        fontsize=7.5,
        framealpha=0.3,
        labelcolor="white",
        facecolor="#1a1d27",
        edgecolor="#444466",
    )

    plt.tight_layout()
    return fig


def fig_to_bytes(fig: plt.Figure) -> bytes:
    """Return PNG bytes from a matplotlib figure."""
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    buf.seek(0)
    data = buf.read()
    plt.close(fig)
    return data
