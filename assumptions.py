"""
assumptions.py  --  STANDARD S2
"Decide what to include and what to ignore: identify a model's assumptions
 and judge whether they're reasonable for the situation."

This file is where our team does S2 in code. It has two parts:

  1. ASSUMPTIONS: every simplification our model makes, our ruling on it,
     and WHY we judged it reasonable (or not) for a "what's hurting my sleep"
     tool.
  2. Three checks that TEST those judgements with numbers instead of
     just stating them:
       a) leave_one_out      - does any one factor decide the answer?
       b) factor_spread      - which factors are even worth including?
       c) occupation_rank_check - is "% poor sleepers" a fair stand-in for
                                  average sleep quality?

Run it with:   python assumptions.py
"""

import itertools

import numpy as np
import pandas as pd

from sleep_model import FACTORS, load_table, risk_index, make_user

SUN_TABLE2_FILE = "data/sun2015_table2.csv"
SUN_TABLE1_FILE = "data/sun2015_table1.csv"

# ---------------------------------------------------------------------------
# Part 1: the assumptions table (situation, our ruling, why)
# ---------------------------------------------------------------------------
ASSUMPTIONS = [
    {"assumption": "Each group's % is a raw rate, not adjusted for the other factors",
     "ruling": "INCLUDE as-is",
     "why": "The papers only publish raw rates. Age, job and gender overlap, so "
            "some effects are double-counted. Fine for ranking habits, not for "
            "exact predictions."},
    {"assumption": "All 6 factors count equally (plain average)",
     "ruling": "INCLUDE",
     "why": "We have no data to weight them. Across all 672 possible people, "
            "leaving any one factor out moves the index by at most 1.54 points."},
    {"assumption": "Pet data uses a different sleep scale (AIS>6, adults 60+) "
                   "than the rest (PSQI>5, adults 18-65)",
     "ruling": "INCLUDE, but flag it",
     "why": "It's the only pet data we found. Dropping pet changes anyone's "
            "index by at most 1.54 points and never changes the suggestions "
            "(those only depend on smoking and drinking)."},
    {"assumption": "Only smoking and drinking are 'changeable'",
     "ruling": "INCLUDE",
     "why": "You can't change your age or gender, and we won't tell someone to "
            "quit their job. Getting a pet is ignored as advice: new owners "
            "(<1 yr) sleep WORSE (34.4%) than non-owners (32.2%)."},
    {"assumption": "Data is from adults in China (2015 and 2026 studies)",
     "ruling": "INCLUDE, state the limit",
     "why": "Sleep habits and jobs differ by country, so numbers for a US "
            "college student are a rough guide only."},
    {"assumption": "Stress, exercise, caffeine, screen time are left out",
     "ruling": "IGNORE",
     "why": "Our two papers don't report them by group, so we can't look them "
            "up. They probably matter, which is why the index isn't a forecast."},
    {"assumption": "Gender is only 'men' or 'women'",
     "ruling": "INCLUDE (data limit)",
     "why": "These are the only two groups the study reports."},
]


def print_assumptions():
    """Print the S2 assumptions table in a readable way."""
    print("STANDARD S2 -- our model's assumptions and our rulings\n")
    for i, a in enumerate(ASSUMPTIONS, start=1):
        print(f"{i}. {a['assumption']}")
        print(f"   ruling: {a['ruling']}")
        print(f"   why:    {a['why']}\n")


# ---------------------------------------------------------------------------
# Part 2: checks that test the judgements above
# ---------------------------------------------------------------------------

def leave_one_out(table, user):
    """Risk index with each factor left out, one at a time.

    Returns {factor_left_out: change in index}. A big number means the answer
    depends heavily on that one factor (and its assumptions).
    """
    full = risk_index(table, user)
    changes = {}
    for left_out in FACTORS:
        kept = [f for f in FACTORS if f != left_out]
        changes[left_out] = risk_index(table, user, kept) - full
    return changes


def worst_leave_one_out(table):
    """Run leave_one_out() for EVERY possible person (3*2*7*2*2*4 = 672).

    Returns {factor: biggest change seen in points}. This is how we checked
    the claim "no single factor decides the answer" for everyone, not just
    for one example person.
    """
    levels = []
    for factor in FACTORS:
        levels.append(list(table[table["factor"] == factor]["level"]))
    worst = {factor: 0.0 for factor in FACTORS}
    # itertools.product gives every combination, like 6 nested for loops
    for combo in itertools.product(*levels):
        user = dict(zip(FACTORS, combo))
        for factor, change in leave_one_out(table, user).items():
            if abs(change) > abs(worst[factor]):
                worst[factor] = change
    return worst


def factor_spread(table):
    """For each factor: best %, worst %, and the gap between them (points).

    A factor with a tiny gap barely changes anyone's index -- that tells us
    what is worth including and how much a suggestion can really help.
    """
    rows = []
    for factor in FACTORS:
        pcts = table[table["factor"] == factor]["poor_sleep_pct"]
        rows.append({"factor": factor, "lowest": pcts.min(),
                     "highest": pcts.max(), "gap": pcts.max() - pcts.min()})
    return pd.DataFrame(rows)


def occupation_rank_check():
    """Do jobs with more poor sleepers (Table 1) also have worse mean PSQI (Table 2)?

    Our model uses "% of people with PSQI > 5". If that ranks jobs the same
    way as the average PSQI score, it's a fair stand-in for sleep quality.
    Returns the rank (Spearman) correlation: +1 means identical order.
    """
    t1 = pd.read_csv(SUN_TABLE1_FILE)
    t1 = t1[t1["variable"] == "Occupation"]
    t2 = pd.read_csv(SUN_TABLE2_FILE)
    merged = pd.merge(t1, t2, left_on="level_in_paper", right_on="occupation_in_paper")
    rank_pct = merged["poor_quality_prevalence_pct"].rank()
    rank_psqi = merged["psqi_mean"].rank()
    return np.corrcoef(rank_pct, rank_psqi)[0, 1]


if __name__ == "__main__":
    table = load_table()
    print_assumptions()

    print("Check (b): spread of each factor (percentage points)")
    print(factor_spread(table).round(2).to_string(index=False))

    user = make_user(20, "men", "student", "yes", "yes", "yes", 3)
    print("\nCheck (a): leave-one-out for a 20-year-old male student who smokes,")
    print("drinks and has had a pet 3 years")
    print(f"  full index: {risk_index(table, user):.2f}%")
    for factor, change in leave_one_out(table, user).items():
        print(f"  without {factor:<10}: {change:+.2f} points")

    print("\nCheck (a, everyone): biggest leave-one-out change over all 672 people")
    for factor, change in worst_leave_one_out(table).items():
        print(f"  {factor:<10}: {change:+.2f} points")

    print(f"\nCheck (c): rank correlation, % poor sleepers vs mean PSQI "
          f"(7 jobs) = {occupation_rank_check():.2f}")
