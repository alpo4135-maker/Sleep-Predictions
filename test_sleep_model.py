"""
test_sleep_model.py  (Verify step)

Hand checks: every expected number below was worked out on paper from the
tables in data/, then compared with what the code gives.

Run it with:   python -m pytest -q        (or:  python test_sleep_model.py)
"""

from build_factor_table import build_table
from sleep_model import (load_table, age_bracket, pet_bracket, make_user,
                         lookup, risk_index, risk_factors, suggestions,
                         after_changes)
from assumptions import leave_one_out

TOL = 1e-6   # how close two decimals must be to count as equal


def test_table_has_20_groups():
    # 3 age + 2 gender + 7 jobs + 2 smoking + 2 drinking + 4 pet = 20
    assert len(build_table()) == 20


def test_pet_percent_from_counts():
    # Tang Table 3: 73 of 212 new owners had insomnia -> 73/212*100 = 34.43%
    assert abs(lookup(load_table(), "pet", "<1 year") - 34.43) < TOL


def test_age_boundaries():
    assert age_bracket(18) == "18-25"
    assert age_bracket(25) == "18-25"
    assert age_bracket(26) == "26-45"
    assert age_bracket(45) == "26-45"
    assert age_bracket(46) == "46-65"


def test_age_outside_study_is_rejected():
    try:
        age_bracket(17)
    except ValueError:
        return
    assert False, "age 17 should have been rejected"


def test_pet_boundaries():
    assert pet_bracket("no", 0) == "none"
    assert pet_bracket("yes", 0.5) == "<1 year"
    assert pet_bracket("yes", 3) == "1-3 years"
    assert pet_bracket("yes", 3.1) == ">3 years"


def test_risk_index_by_hand():
    # Person A: 20, man, student, smokes, drinks, pet 3 years
    # (24.12 + 25.85 + 24.31 + 29.30 + 28.11 + 24.73) / 6 = 26.07
    user = make_user(20, "men", "student", "yes", "yes", "yes", 3)
    hand = (24.12 + 25.85 + 24.31 + 29.30 + 28.11 + 24.73) / 6
    assert abs(risk_index(load_table(), user) - hand) < TOL


def test_quitting_both_lowers_index_by_075():
    # smoking gap 29.30-26.34 = 2.96, drinking gap 28.11-26.57 = 1.54
    # drop = (2.96 + 1.54) / 6 = 0.75 points, for ANY smoker+drinker
    table = load_table()
    user = make_user(50, "women", "industrial/construction", "yes", "yes", "no")
    drop = risk_index(table, user) - after_changes(table, user)
    assert abs(drop - 0.75) < TOL


def test_no_suggestions_for_non_smoker_non_drinker():
    user = make_user(35, "women", "professional", "no", "no", "yes", 5)
    assert suggestions(load_table(), user) == {}


def test_never_suggests_unchangeable_factors():
    user = make_user(50, "women", "industrial/construction", "yes", "yes", "no")
    changes = suggestions(load_table(), user)
    assert list(changes.keys()) == ["smoking", "drinking"]


def test_risk_factors_person_b():
    # Person B: every group is above its factor's average except none
    user = make_user(50, "women", "industrial/construction", "yes", "yes", "no")
    flagged = risk_factors(load_table(), user)
    assert flagged == ["age", "gender", "occupation", "smoking", "drinking", "pet"]


def test_leave_one_out_by_hand():
    # Person A without pet: (24.12+25.85+24.31+29.30+28.11)/5 = 26.338
    # change = 26.338 - 26.07 = +0.268
    user = make_user(20, "men", "student", "yes", "yes", "yes", 3)
    changes = leave_one_out(load_table(), user)
    full = (24.12 + 25.85 + 24.31 + 29.30 + 28.11 + 24.73) / 6
    without_pet = (24.12 + 25.85 + 24.31 + 29.30 + 28.11) / 5
    assert abs(changes["pet"] - (without_pet - full)) < TOL


if __name__ == "__main__":
    tests = [f for name, f in list(globals().items()) if name.startswith("test_")]
    for t in tests:
        t()
        print("passed:", t.__name__)
    print(f"All {len(tests)} checks passed")
