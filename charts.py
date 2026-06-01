

import matplotlib
matplotlib.use("Agg")          
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

from analytics import (
    get_category_totals,
    get_monthly_series_for_chart,
)
from ml_model import get_trend_line
from utils import CATEGORY_COLORS


BG_COLOR   = "#1A1D27"
TEXT_COLOR = "#FFFFFF"
MUTED      = "#8892A4"
ACCENT     = "#6C63FF"
ACCENT2    = "#FF6584"


def _apply_dark_style(fig, ax):

    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)
    for spine in ax.spines.values():
        spine.set_edgecolor("#2A2D3E")
    ax.grid(axis="y", color="#2A2D3E", linewidth=0.6, alpha=0.7)
    ax.set_axisbelow(True)


def pie_chart(width=5, height=4):
 
    fig, ax = plt.subplots(figsize=(width, height))
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)

    totals = get_category_totals()

    if not totals:
        ax.text(0.5, 0.5, "No data yet",
                ha="center", va="center",
                color=MUTED, fontsize=12, transform=ax.transAxes)
        ax.axis("off")
        return fig, ax

    labels = list(totals.keys())
    values = list(totals.values())
    colors = [CATEGORY_COLORS.get(l, ACCENT) for l in labels]

    wedges, texts, autotexts = ax.pie(
        values,
        labels=None,
        colors=colors,
        autopct="%1.1f%%",
        startangle=140,
        pctdistance=0.82,
        wedgeprops={"linewidth": 2, "edgecolor": BG_COLOR},
    )

    for at in autotexts:
        at.set_color(TEXT_COLOR)
        at.set_fontsize(8)

    patches = [mpatches.Patch(color=colors[i], label=labels[i])
               for i in range(len(labels))]
    ax.legend(handles=patches, loc="center left", bbox_to_anchor=(1, 0.5),
              frameon=False, labelcolor=TEXT_COLOR, fontsize=8)

    ax.set_title("Spending by Category", color=TEXT_COLOR,
                 fontsize=11, pad=12, fontweight="bold")
    fig.tight_layout()
    return fig, ax


def bar_chart(width=6, height=4):
    """
    Returns a (fig, ax) showing monthly expense totals as a bar chart.
    """
    fig, ax = plt.subplots(figsize=(width, height))
    _apply_dark_style(fig, ax)

    labels, values = get_monthly_series_for_chart()

    if not labels:
        ax.text(0.5, 0.5, "No data yet",
                ha="center", va="center",
                color=MUTED, fontsize=12, transform=ax.transAxes)
        return fig, ax

    x_pos = np.arange(len(labels))

    bar_colors = plt.cm.cool(np.linspace(0.3, 0.9, len(values)))  # type: ignore[attr-defined]
    bars = ax.bar(x_pos, values, color=bar_colors, width=0.55,
                  edgecolor=BG_COLOR, linewidth=1.2)

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + max(values) * 0.01,
                f"₹{val:,.0f}",
                ha="center", va="bottom",
                color=TEXT_COLOR, fontsize=7.5)

    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("Amount (Rs.)", color=MUTED, fontsize=9)
    ax.set_title("Monthly Expenses", color=TEXT_COLOR,
                 fontsize=11, fontweight="bold", pad=10)
    fig.tight_layout()
    return fig, ax


def line_chart(width=6, height=4):

    fig, ax = plt.subplots(figsize=(width, height))
    _apply_dark_style(fig, ax)

    labels, values = get_monthly_series_for_chart()

    if not labels:
        ax.text(0.5, 0.5, "No data yet",
                ha="center", va="center",
                color=MUTED, fontsize=12, transform=ax.transAxes)
        return fig, ax

    x_pos = np.arange(len(labels))

    ax.plot(x_pos, values, color=ACCENT2, linewidth=2.5,
            marker="o", markersize=6, label="Actual", zorder=3)

    ax.fill_between(x_pos, values, alpha=0.12, color=ACCENT2)

    if len(values) >= 2:
        trend = get_trend_line(labels, values)
        ax.plot(x_pos, trend, color=ACCENT, linewidth=1.5,
                linestyle="--", label="Trend", zorder=2)

    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("Amount (Rs.)", color=MUTED, fontsize=9)
    ax.set_title("Expense Trend", color=TEXT_COLOR,
                 fontsize=11, fontweight="bold", pad=10)
    ax.legend(frameon=False, labelcolor=TEXT_COLOR, fontsize=8)
    fig.tight_layout()
    return fig, ax
