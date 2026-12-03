"""
sleep_model.py  (Analyze step: the core of the project)

Turns a person's answers into a POOR-SLEEP RISK INDEX and suggestions.

How the index works
-------------------
For each of the 6 factors (age, gender, occupation, smoking, drinking, pet)
we look up the percentage of people in the person's group who reported
poor sleep. The risk index is the plain average of those 6 percentages.

    risk index = (p_age + p_gender + p_occupation + p_smoking + p_drinking + p_pet) / 6

Lower is better. It is NOT a probability and NOT a medical diagnosis --
it is a way to compare one set of habits with another.

The assumptions behind this (and our judgement of them) are in assumptions.py.
"""

import pandas as pd

TABLE_FILE = "data/factor_table.csv"

FACTORS = ["age", "gender", "occupation", "smoking", "drinking", "pet"]
CHANGEABLE = ["smoking", "drinking"]
OCCUPATIONS = ["government", "professional", "farmer", "industrial/construction",
               "business/service", "student", "other"]


def load_table(path=TABLE_FILE):
    """Read the clean factor table made by build_factor_table.py."""
    return pd.read_csv(path)


# ---------- turning raw answers into the papers' groups ----------

def age_bracket(age):
    """Put an age in years into one of the study's three age groups."""
    if age < 18 or age > 65:
        raise ValueError("The study only covers ages 18 to 65")
    if age <= 25:
        return "18-25"
    elif age <= 45:
        return "26-45"
    else:
        return "46-65"


def pet_bracket(has_pet, years):
    """Put pet ownership into one of Tang et al.'s four groups."""
    if has_pet == "no":
        return "none"
    if years < 0:
        raise ValueError("Years owned can't be negative")
    if years < 1:
        return "<1 year"
    elif years <= 3:
        return "1-3 years"
    else:
        return ">3 years"


def make_user(age, gender, occupation, smoking, drinking, has_pet, pet_years=0):
    """Bundle a person's answers into one dictionary of groups."""
    if gender not in ["men", "women"]:
        raise ValueError("gender must be 'men' or 'women' (the study's groups)")
    if occupation not in OCCUPATIONS:
        raise ValueError(f"occupation must be one of {OCCUPATIONS}")
    return {
        "age": age_bracket(age),
        "gender": gender,
        "occupation": occupation,
        "smoking": smoking,
        "drinking": drinking,
        "pet": pet_bracket(has_pet, pet_years),
    }


# ---------- the model ----------

def lookup(table, factor, level):
    """Return the % of people in one group with poor sleep."""
    row = table[(table["factor"] == factor) & (table["level"] == level)]
    if len(row) == 0:
        raise ValueError(f"No data for {factor} = {level}")
    return float(row["poor_sleep_pct"].iloc[0])


def group_rates(table, user, factors=FACTORS):
    """Look up the user's % for every factor. Returns a dictionary."""
    rates = {}
    for factor in factors:
        rates[factor] = lookup(table, factor, user[factor])
    return rates


def risk_index(table, user, factors=FACTORS):
    """Average of the user's group percentages (lower is better)."""
    rates = group_rates(table, user, factors)
    return sum(rates.values()) / len(rates)


def factor_average(table, factor):
    """Plain average of every group's % for one factor."""
    rows = table[table["factor"] == factor]
    return rows["poor_sleep_pct"].mean()


def risk_factors(table, user):
    """List the factors where the user's group is worse than that factor's average."""
    flagged = []
    for factor in FACTORS:
        if lookup(table, factor, user[factor]) > factor_average(table, factor):
            flagged.append(factor)
    return flagged


def best_level(table, factor):
    """The group with the lowest poor-sleep % for one factor."""
    rows = table[table["factor"] == factor]
    best_row = rows.loc[rows["poor_sleep_pct"].idxmin()]
    return best_row["level"]


def suggestions(table, user):
    """For changeable habits only, which switch would help? {factor: better level}"""
    changes = {}
    for factor in CHANGEABLE:
        best = best_level(table, factor)
        if user[factor] != best:
            changes[factor] = best
    return changes


def after_changes(table, user):
    """The risk index the user would have after following every suggestion."""
    new_user = user.copy()
    for factor, level in suggestions(table, user).items():
        new_user[factor] = level
    return risk_index(table, new_user)
