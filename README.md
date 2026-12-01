# Sleep-Predictions

[Uploading README.md…]()
# What's keeping you from sleeping better?

We predict how well someone sleeps from a handful of lifestyle facts (age, gender, occupation, smoking, drinking, pet ownership) and tell them which of those they can change to sleep better. We measure sleep quality with the **PSQI** (Pittsburgh Sleep Quality Index, 0 to 21). **Lower is better**, and a score above 5 means poor sleep.

- **Predict:** for each of your answers, look up the average PSQI of people in that group (from published studies). Your predicted PSQI is the average of those numbers.
- **Flag:** any answer whose group average is above 5 is called a risk factor.
- **Suggest:** for the habits you can actually change (smoking, drinking), find the better answer and show what your score would be if you switched.

> **Heads up:** the numbers in `data/factor_table.csv` are **placeholders** until we copy the real values from the source tables (see *Where the data comes from*). The results below only show the tool works, not what the studies found.

## Results

[![before and after](figures/figure1.png)](figures/figure1.png)

Example user: 20-year-old male student who smokes, drinks, and has owned a pet for 3 years.

|                         | predicted PSQI | poor sleep (>5)? |
| ----------------------- | -------------- | ---------------- |
| Now                     | 5.77           | yes              |
| After quitting smoking and drinking | 5.52 | yes         |

(Placeholder data.) Quitting smoking helps the most, and drinking helps less. Even with both changes this user stays above 5, because the factors they *can't* change (age, occupation) also count.

## How it works

`sleep_model.py` has all the logic.

- `age_bracket`, `pet_bracket`: turn raw answers into the table's group labels.
- `make_user`: bundle the answers into one dictionary.
- `load_table`, `lookup`: read the average PSQI for one factor and answer.
- `predicted_psqi`: the average across all of the user's answers.
- `risk_factors`: answers whose group average is above 5.
- `best_level`, `suggestions`: the best answer for each changeable factor, ranked by how much it helps.
- `after_changes`: predicted PSQI if the user switches to those answers.

`make_plots.py` draws the before/after bar chart. `main.py` asks the questions on the command line and prints the feedback.

A few simplifications are worth knowing about:

- We take a plain average, so every factor counts equally. A fitted regression would weight them by how much they matter.
- Each factor is looked up by itself. We ignore that factors overlap (students are young, for example).
- Only smoking and drinking count as changeable. We never suggest getting a pet or changing jobs.
- Age brackets are 18-25, 26-45, 46-65. Our first draft overlapped at 25 and 45.
- The studies report group averages, so the prediction is a population average, not a medical forecast for one person.

## Where the data comes from

- Age, gender, occupation, smoking, drinking: https://pmc.ncbi.nlm.nih.gov/articles/PMC4363513/ (Table 1), retrieved ____
- Pet ownership and how long: https://pmc.ncbi.nlm.nih.gov/articles/PMC12908031/ (Table 3), retrieved ____
- Stretch goal: Tharmalingam, "Sleep Health and Lifestyle Dataset", Kaggle (2023), for stress, activity, and weight.

Dated specs live in `spec_history/`.

## Running it

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest          # checks we can do by hand
.venv/bin/python main.py --age 20 --gender men --occupation student \
    --smoking yes --drinking yes --pet yes --pet-years 3    # writes figures/
```

Options for `--occupation`: government, professional, farmer, industrial/construction, business/service, student, other.
