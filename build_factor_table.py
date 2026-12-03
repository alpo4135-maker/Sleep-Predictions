"""
build_factor_table.py  (Process step)

Turns the three tables we copied by hand out of the two papers into ONE clean
table that the rest of the project reads: data/factor_table.csv

    inputs : data/sun2015_table1.csv   (Sun et al. 2015, Table 1)
             data/tang2026_pet.csv     (Tang et al. 2026, Tables 1 and 3)
    output : data/factor_table.csv     (one row per group, e.g. "smoking, yes")

Every output row has the same columns:
    factor, level, poor_sleep_pct, changeable, source

Run it with:   python build_factor_table.py
"""

import pandas as pd

SUN_FILE = "data/sun2015_table1.csv"
TANG_FILE = "data/tang2026_pet.csv"
OUT_FILE = "data/factor_table.csv"

# The papers use their own labels. This dictionary translates
# (paper's variable, paper's level)  ->  (our factor, our level).
# Note: the paper spells farmer "Famer" -- we keep their spelling here so
# the lookup matches the copied table exactly.
SUN_LABELS = {
    ("Sex", "Men"): ("gender", "men"),
    ("Sex", "Women"): ("gender", "women"),
    ("Age", "18-25"): ("age", "18-25"),
    ("Age", "25-<=45"): ("age", "26-45"),
    ("Age", "45-<=65"): ("age", "46-65"),
    ("Occupation", "Civil"): ("occupation", "government"),
    ("Occupation", "Professional"): ("occupation", "professional"),
    ("Occupation", "Worker"): ("occupation", "industrial/construction"),
    ("Occupation", "Famer"): ("occupation", "farmer"),
    ("Occupation", "Business man/service"): ("occupation", "business/service"),
    ("Occupation", "Students"): ("occupation", "student"),
    ("Occupation", "Others"): ("occupation", "other"),
    ("Smoking", "No"): ("smoking", "no"),
    ("Smoking", "yes"): ("smoking", "yes"),
    ("Drinking", "No"): ("drinking", "no"),
    ("Drinking", "Yes"): ("drinking", "yes"),
}

# S2 decision: only habits a person can actually change get suggestions.
CHANGEABLE_FACTORS = ["smoking", "drinking"]


def sun_rows():
    """Read Sun et al. Table 1 and return a list of rows in our format."""
    sun = pd.read_csv(SUN_FILE)
    rows = []
    for i in range(len(sun)):
        paper_var = sun["variable"][i]
        paper_level = sun["level_in_paper"][i]
        factor, level = SUN_LABELS[(paper_var, paper_level)]
        pct = sun["poor_quality_prevalence_pct"][i]   # % with PSQI > 5
        rows.append({
            "factor": factor,
            "level": level,
            "poor_sleep_pct": round(float(pct), 2),
            "changeable": "yes" if factor in CHANGEABLE_FACTORS else "no",
            "source": f"Sun 2015 Table 1, {paper_var}: {paper_level} (PSQI>5)",
        })
    return rows


def tang_rows():
    """Read Tang et al. pet counts and turn counts into percentages."""
    tang = pd.read_csv(TANG_FILE)
    rows = []
    for i in range(len(tang)):
        n_total = tang["n_total"][i]
        n_insomnia = tang["n_insomnia"][i]
        pct = n_insomnia / n_total * 100          # e.g. 73 / 212 * 100 = 34.43
        rows.append({
            "factor": "pet",
            "level": tang["group"][i],
            "poor_sleep_pct": round(float(pct), 2),
            "changeable": "no",
            "source": f"Tang 2026 {tang['where_in_paper'][i]}: "
                      f"{n_insomnia}/{n_total} (AIS>6)",
        })
    return rows


def check_table(table):
    """Stop with an error if the finished table has an obvious problem."""
    if table.duplicated(["factor", "level"]).any():
        raise ValueError("A group appears twice in the factor table")
    if not table["poor_sleep_pct"].between(0, 100).all():
        raise ValueError("A percentage is outside 0-100")
    if len(table) != 20:
        raise ValueError(f"Expected 20 groups, found {len(table)}")


def build_table():
    """Combine both papers into one DataFrame."""
    table = pd.DataFrame(sun_rows() + tang_rows())
    check_table(table)
    return table


if __name__ == "__main__":
    table = build_table()
    table.to_csv(OUT_FILE, index=False)
    print(f"Wrote {len(table)} groups to {OUT_FILE}")
    print(table[["factor", "level", "poor_sleep_pct", "changeable"]].to_string(index=False))
