"""
main.py  --  START HERE

Asks you six questions, then prints your poor-sleep risk index, your risk
factors, what you could change, and saves a before/after bar chart to
figures/my_result.png.

Run it with:   python main.py
"""

from sleep_model import (OCCUPATIONS, load_table, make_user, group_rates,
                         risk_index, risk_factors, suggestions, after_changes,
                         factor_average)
from plotting import plot_before_after


def ask_choice(question, choices):
    """Keep asking until the answer is one of the allowed choices."""
    while True:
        answer = input(f"{question} {choices}: ").strip().lower()
        if answer in choices:
            return answer
        print("  Please type one of the choices exactly.")


def ask_number(question, low, high):
    """Keep asking until the answer is a number between low and high."""
    while True:
        try:
            value = float(input(f"{question} ({low}-{high}): "))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"  Please type a number from {low} to {high}.")


def main():
    print("=== Sleep Predictions: what's keeping you from sleeping better? ===\n")
    age = ask_number("Your age", 18, 65)
    gender = ask_choice("Gender", ["men", "women"])
    occupation = ask_choice("Occupation", OCCUPATIONS)
    smoking = ask_choice("Do you smoke?", ["yes", "no"])
    drinking = ask_choice("Do you drink alcohol?", ["yes", "no"])
    has_pet = ask_choice("Do you own a pet?", ["yes", "no"])
    pet_years = 0
    if has_pet == "yes":
        pet_years = ask_number("How many years have you had it?", 0, 50)

    table = load_table()
    user = make_user(age, gender, occupation, smoking, drinking, has_pet, pet_years)
    now = risk_index(table, user)
    after = after_changes(table, user)

    print("\nYour groups and the % of people in each who sleep poorly:")
    for factor, pct in group_rates(table, user).items():
        print(f"  {factor:<10} {user[factor]:<24} {pct:5.2f}%"
              f"   (average for {factor}: {factor_average(table, factor):.2f}%)")

    print(f"\nYour poor-sleep risk index: {now:.2f}%  (lower is better)")

    flagged = risk_factors(table, user)
    if len(flagged) > 0:
        print("Risk factors (your group is worse than average):", ", ".join(flagged))
    else:
        print("None of your groups is worse than average.")

    changes = suggestions(table, user)
    if len(changes) > 0:
        for factor, better in changes.items():
            print(f"Suggestion: change {factor} from '{user[factor]}' to '{better}'")
        print(f"Your index after these changes: {after:.2f}%  "
              f"({after - now:+.2f} points)")
    else:
        print("You're already in the best group for every habit we can change.")

    print("\nThis is an average of group rates from two studies of adults in China,")
    print("not a medical prediction. See assumptions.py for what the model ignores.")

    plot_before_after(["You"], [now], [after], "figures/my_result.png")
    print("Saved figures/my_result.png")


if __name__ == "__main__":
    main()
