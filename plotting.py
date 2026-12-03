"""
plotting.py  (figures)

Functions that draw our figures, plus a block at the bottom that makes the
three report figures for three example people.

Run it with:   python plotting.py      -> saves figures/figure1-3.png
"""

import matplotlib.pyplot as plt

from sleep_model import (FACTORS, load_table, make_user, risk_index,
                         after_changes)
from assumptions import leave_one_out

plt.rcParams["font.size"] = 12   # big enough to read on paper

# One colour per factor, used in figure 2
COLORS = {"age": "tab:blue", "gender": "tab:orange", "occupation": "tab:green",
          "smoking": "tab:red", "drinking": "tab:purple", "pet": "tab:brown"}


def plot_before_after(names, now, after, filename):
    """Grouped bars: each person's risk index now vs. after the suggested changes."""
    x = list(range(len(names)))
    width = 0.38
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars1 = ax.bar([i - width / 2 for i in x], now, width, label="Now", color="tab:gray")
    bars2 = ax.bar([i + width / 2 for i in x], after, width,
                   label="After quitting smoking/drinking", color="tab:green")
    ax.bar_label(bars1, fmt="%.2f")
    ax.bar_label(bars2, fmt="%.2f")
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_ylabel("Poor-sleep risk index (%)")
    ax.set_ylim(20, 33)   # zoomed in so the small differences are visible
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(filename, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def plot_group_rates(table, filename):
    """Horizontal bars of every group's poor-sleep %, coloured by factor."""
    labels = []
    values = []
    colors = []
    for factor in FACTORS:
        rows = table[table["factor"] == factor]
        for i in range(len(rows)):
            labels.append(f"{factor}: {rows['level'].iloc[i]}")
            values.append(rows["poor_sleep_pct"].iloc[i])
            colors.append(COLORS[factor])

    fig, ax = plt.subplots(figsize=(8, 7))
    ax.barh(labels, values, color=colors)
    ax.invert_yaxis()                      # first group at the top
    ax.set_xlabel("People in the group reporting poor sleep (%)")
    ax.set_xlim(15, 36)
    for i in range(len(values)):
        ax.text(values[i] + 0.2, i, f"{values[i]:.1f}", va="center", fontsize=10)
    fig.tight_layout()
    fig.savefig(filename, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def plot_leave_one_out(changes, filename):
    """Bars: how much the index moves when each factor is left out (S2 check)."""
    factors = list(changes.keys())
    values = list(changes.values())
    colors = [COLORS[f] for f in factors]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(factors, values, color=colors)
    ax.bar_label(bars, fmt="%+.2f")
    ax.axhline(0, color="black", linewidth=1)
    ax.margins(y=0.15)   # room for the labels
    ax.set_xlabel("Factor left out of the average")
    ax.set_ylabel("Change in risk index (points)")
    fig.tight_layout()
    fig.savefig(filename, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# The three example people used in the report
EXAMPLES = [
    ("A: 20, man, student,\nsmokes, drinks, pet 3 yrs",
     make_user(20, "men", "student", "yes", "yes", "yes", 3)),
    ("B: 50, woman, industrial,\nsmokes, drinks, no pet",
     make_user(50, "women", "industrial/construction", "yes", "yes", "no", 0)),
    ("C: 35, woman, professional,\nno smoking/drinking, pet 5 yrs",
     make_user(35, "women", "professional", "no", "no", "yes", 5)),
]


if __name__ == "__main__":
    table = load_table()
    names = [name for name, user in EXAMPLES]
    now = [risk_index(table, user) for name, user in EXAMPLES]
    after = [after_changes(table, user) for name, user in EXAMPLES]

    plot_before_after(names, now, after, "figures/figure1.png")
    plot_group_rates(table, "figures/figure2.png")
    plot_leave_one_out(leave_one_out(table, EXAMPLES[0][1]), "figures/figure3.png")

    for i in range(len(names)):
        print(f"{names[i].replace(chr(10), ' ')}: now {now[i]:.2f}%, after {after[i]:.2f}%")
    print("Saved figures/figure1.png, figure2.png, figure3.png")
