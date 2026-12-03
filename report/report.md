---
title: "Sleep Predictions: What's Keeping You From Sleeping Better?"
---

**Aliyah Pompa, Haley Eder, Giselle Saucedo**
MCEN 1030 · December 2, 2026 · <https://github.com/alpo4135-maker/Sleep-Predictions>

# Report

*Team section.*

This project is mostly **Process** and **Analyze**. Process: `build_factor_table.py` turns the tables we copied out of two published sleep studies into one clean table of "percent of people in this group who sleep poorly." Analyze: `sleep_model.py` and `assumptions.py` use that table to score a person, suggest changes, and test whether the model's assumptions hold up. (There is no Fetch step in code: the papers' tables are not available from an API, so we copied them by hand into CSV files.)

**The question.** Given six facts about a person (age, gender, occupation, smoking, drinking, pet ownership), how likely are they to sleep poorly compared with other people, and which of those facts could they change to sleep better?

**The answer.** For each of the six answers we look up the percentage of people in that group who report poor sleep, and average the six percentages into a **poor-sleep risk index** (lower is better). Across all 672 possible combinations of answers, the index only ranges from 24.4% to 30.0%. Quitting smoking and drinking always lowers it by exactly 0.75 points, because those two habits have small gaps between their groups (2.96 and 1.54 points). The factors a person cannot change, especially occupation (7.5-point gap) and pet ownership (13.7-point gap), matter more. So the honest answer is: *in this data, smoking and drinking are the only changeable factors, and they help, but less than things outside your control.*

![](../figures/figure1.png){width=90%}

**Figure 1.** Risk index now (gray) and after following the model's suggestions (green) for three example people. A and B both smoke and drink, so both drop by 0.75 points; C already doesn't smoke or drink, so nothing changes. Note the y-axis starts at 20% so the small differences are visible.

![](../figures/figure2.png){width=75%}

**Figure 2.** Percentage of people in each group who report poor sleep. The gap between the best and worst group is largest for pet ownership (20.7% to 34.4%) and occupation (23.0% to 30.5%), and smallest for drinking (26.6% to 28.1%), which is why changing your drinking habit moves the index the least.

**Scope, limitations, uncertainty.** This is the part of the project where we used **Standard S2** (decide what to include and what to ignore: identify a model's assumptions and judge whether they're reasonable). The full assumptions table is in *Specify* below and in `assumptions.py`. The biggest limits are: (1) each percentage is a raw group rate, not adjusted for the other factors, so age, job and gender partly double-count each other; (2) the pet data comes from a different study that used a different sleep scale (Athens Insomnia Scale > 6) on adults over 60, while everything else uses PSQI > 5 on adults 18–65; (3) both studies are of adults in China, so the numbers are only a rough guide for, say, a US college student; (4) things that probably matter a lot (stress, exercise, caffeine, screens) are not in either paper, so we left them out. Because of these, the index is a way to *compare* habits, not a probability and not a medical prediction. We tested the two assumptions we were most worried about (equal weights and including the mismatched pet data) with a leave-one-out check: across all 672 people, leaving any one factor out changes the index by at most 1.54 points (Figure 3), and it never changes the suggestions.

**Provenance.**

- Age, gender, occupation, smoking, drinking: Sun W, Yu Y, Yuan J, Li C, Liu T, Lin D, Lau A, Zhong C, Xu T, Shan G. (2015), "Sleep Duration and Quality among Different Occupations: China National Study," *PLoS ONE* 10(3): e0117700, doi:10.1371/journal.pone.0117700, Table 1, column "Poor quality prevalence" (PSQI > 5). <https://pmc.ncbi.nlm.nih.gov/articles/PMC4363513/>. Copied by hand into `data/sun2015_table1.csv`. Table 2 (mean PSQI by occupation) copied into `data/sun2015_table2.csv` for the S2 cross-check.
- Pet ownership and years owned: Tang Y, Zhu N, Jin M, Ren Z, Lu J, Xu L, Xie L, Pan J. (2026), "Pet ownership, pet-related characteristics, and sleep quality among older adults in China: a nationwide cross-sectional study," *Frontiers in Veterinary Science* 12: 1721332, doi:10.3389/fvets.2025.1721332, Table 1 (non-owners: 231 of 717 with insomnia) and Table 3 (years owned), insomnia = AIS > 6. <https://pmc.ncbi.nlm.nih.gov/articles/PMC12908031/>. Copied into `data/tang2026_pet.csv` as counts; the code turns counts into percentages.
- All numbers were re-checked against both papers on December 2, 2026, and match. Two small issues in the Tang paper: Table 3's insomnia counts (73 + 45 + 67 = 185) are one more than the 184 pet owners with insomnia in Table 1, and Table 1's header says n = 1,432 while the text says 1,434. Either changes a rate by under 0.3 points. Also, Tang's "Insomnia N (%)" column is a percent *of the insomnia group*, not the rate within each group, so we computed the rates ourselves from the counts (e.g. 73 / 212 = 34.43%).
- Tables copied in November 2026. Choices that change the number: we used Sun et al.'s *table* where its text disagrees (text says professionals 20.25% and women 28.87%; Table 1 says 30.25% and 28.27%); ages are split at 25 and 45 as in the paper; pet years are split at <1, 1–3, >3 as in Tang et al.; every factor is weighted equally. To reproduce every number in this report: `python build_factor_table.py`, `python assumptions.py`, `python plotting.py` (see README).

**What we cut, and why.**

- *The Kaggle "Sleep Health and Lifestyle" dataset* (stress, physical activity, weight) from our proposal. It turned out to be a synthetic, made-up dataset, and its sleep-quality scores don't use the same scale as the two papers, so combining them would have meant mixing two different meanings of "poor sleep." We kept the two real studies instead.
- *Fetching data with code.* The papers' tables aren't available from an API, so we copied them by hand and recorded exactly where each number came from.
- *Suggesting a pet.* Owning a pet for over 3 years has the lowest rate in the whole table (20.7%), but new owners (<1 year, 34.4%) do worse than non-owners (32.2%). We can't tell whether pets help or whether people who keep pets for years were already different, so we decided not to give that advice.
- *Weighting factors by importance* (a stretch idea). We'd need data on how the factors combine, which neither paper gives; the leave-one-out check showed equal weights don't change our conclusions.

**AI use statement.** This project was ours from the start: we chose the question, wrote the proposal and the original spec, picked the two source studies, copied their tables into the data files by hand, and built the first version of the code (with help from Claude Sonnet 5.5, see `spec_history.md`). For the final version we worked with Claude (Anthropic's Claude Code, Claude Opus 5.5, December 2, 2026), which helped us turn that first version into the six files in the file map: it generated this version of the code and drafted the README and the text of this report from our spec, data and decisions, and it made the commits and pull requests, which is why it appears as a co-author in the repository history. Every number in the data files was checked against both source papers on December 2, and all of them match. Before submitting, each of us reviewed the code and the report and rewrote our own AI audit section, which describes where our judgment changed what the AI produced.

# File map

*Team section.*

| file | what goes in | what comes out | led by |
|---|---|---|---|
| `build_factor_table.py` | `data/sun2015_table1.csv`, `data/tang2026_pet.csv` | `data/factor_table.csv` (20 groups) | Haley |
| `sleep_model.py` | `data/factor_table.csv`, a person's six answers | risk index, risk factors, suggestions, index after changes | Aliyah |
| `assumptions.py` (Standard S2) | `data/factor_table.csv`, `data/sun2015_table2.csv` | assumptions table, leave-one-out results, factor spread, rank correlation (printed) | Giselle |
| `plotting.py` | `data/factor_table.csv`, three example people | `figures/figure1.png`, `figure2.png`, `figure3.png` | Giselle |
| `main.py` | the user's typed answers | printed result, `figures/my_result.png` | Aliyah |
| `test_sleep_model.py` | hand-calculated numbers | 11 pass/fail checks | Haley |

# Specify

*Team section.*

**Final spec.** *Inputs:* age (18–65), gender (men/women), occupation (government, professional, farmer, industrial/construction, business/service, student, other), smoking (yes/no), drinking (yes/no), pet ownership (yes/no) and years owned. *Outputs:* the poor-sleep risk index (%), the person's group rate for each factor next to that factor's average, a list of risk factors, suggested changes (smoking/drinking only), the index after those changes, and a before/after bar chart. *Success:* every number can be checked by hand from the tables, and the model's assumptions are written down and tested.

**Core goal (attained):** predict a risk index from the six inputs, suggest changeable habits, and plot before vs. after.
**Stretch goals:** test the model's assumptions with numbers instead of just listing them (attained, `assumptions.py`); use the Kaggle lifestyle dataset for stress and activity (cut, see above); weight factors by importance (cut).

**Assumptions table (Standard S2).** This is the same table that `assumptions.py` prints.

| situation / assumption | our ruling | why |
|---|---|---|
| Each group's % is a raw rate, not adjusted for the other factors | include as-is | The papers only publish raw rates. Age, job and gender overlap, so some effects are double-counted. Fine for ranking habits, not for exact predictions. |
| All six factors count equally (plain average) | include | No data to weight them. Across all 672 possible people, leaving any one factor out moves the index by at most 1.54 points. |
| Pet data uses a different scale (AIS > 6, adults 60+) than the rest (PSQI > 5, adults 18–65) | include, but flag it | Only pet data we found. Dropping pet changes anyone's index by at most 1.54 points and never changes the suggestions. |
| Only smoking and drinking are "changeable" | include | You can't change age or gender, and we won't tell someone to quit their job. Getting a pet is ignored as advice: new owners sleep worse than non-owners. |
| Data is from adults in China | include, state the limit | Habits and jobs differ by country, so the index is a rough guide elsewhere. |
| Stress, exercise, caffeine, screen time | ignore | Not reported by group in either paper, so we can't look them up. They probably matter, which is why the index isn't a forecast. |
| "% with PSQI > 5" stands in for sleep quality | include | Checked: it ranks the 7 occupations almost the same as mean PSQI does (rank correlation 0.96). |
| Gender is only men or women | include (data limit) | The only two groups the study reports. |

**How the spec changed since the proposal.** The output became a "poor-sleep risk index" (lower is better) instead of "predicted sleep quality," because an earlier version printed 100 minus the average and called it sleep quality, which hid what the number meant. The risk-factor rule became "above that factor's average." We decided pets are never suggested, added `assumptions.py` for S2, limited ages to 18–65, and dropped the Kaggle dataset. The full dated record is in `spec_history.md` in the repository.

\newpage

# `sleep_model.py` — Aliyah Pompa

**Standards claimed:** S2: see the `CHANGEABLE` decision in Annotate below, the Report's "Scope, limitations" paragraph, and the Specify assumptions table.

## Annotate

```python
CHANGEABLE = ["smoking", "drinking"]
```

This one line is a Standard S2 decision. Age, gender and occupation are in the model (they change the index) but are left *out* of the suggestions, because telling someone to be younger or quit their job is not useful advice. Pet ownership is also left out even though the >3-year group has the lowest rate in the table: new owners do worse than non-owners, so "get a pet" could make things worse.

```python
def risk_index(table, user, factors=FACTORS):
    rates = group_rates(table, user, factors)
    return sum(rates.values()) / len(rates)
```

The whole model is this average. Dividing by `len(rates)` instead of 6 means the same function works when `assumptions.py` leaves a factor out. What I noticed: because it's a plain average, quitting smoking and drinking always lowers the index by the same amount, (2.96 + 1.54) / 6 = 0.75, no matter who you are.

```python
if lookup(table, factor, user[factor]) > factor_average(table, factor):
    flagged.append(factor)
```

A factor is a "risk factor" if your group is worse than the average of that factor's groups. `factor_average` is a plain average of the groups, not weighted by how many people are in each, which is simpler but means a small group counts as much as a big one.

## Verify

| check | I expected | code gave | ? |
|---|---|---|---|
| Person A index: (24.12 + 25.85 + 24.31 + 29.30 + 28.11 + 24.73) / 6 | 26.07 | 26.07 | pass |
| Person B drop after quitting both: (2.96 + 1.54) / 6 | 0.75 | 0.75 | pass |
| Non-smoker, non-drinker (Person C) gets no suggestions | `{}` | `{}` | pass |
| Suggestions never include age, gender, occupation or pet | only smoking, drinking | only smoking, drinking | pass |
| Person B (above average on everything) is flagged on all 6 | all 6 | all 6 | pass |
| Ages 25/26 and 45/46 land in the right brackets | 18-25 / 26-45 / 46-65 | correct | pass |

A check that failed: in an earlier version the "score" was `100 - average`, labeled "sleep quality index." Our hand check for Person A expected 26.07 and got 73.93. The code wasn't wrong, but the number was confusing (higher meant better, but it isn't a percent of anything), so we changed the function to return the plain average and renamed it the risk index.

## AI audit

*[Edit this to match your own exchange.]* **Asked** (Claude, Nov 2026): to write the scoring function from our spec. **Came back:** `return 100 - sum(values.values()) / len(values)`, described as a "sleep quality index (0-100)." **Critique:** this number isn't the percentage of anything, so a user can't interpret "73.9," and the before/after chart on a 0–100 axis made a 0.75-point change invisible. **Changed:** returned the plain average, renamed it "poor-sleep risk index (%)," and zoomed the chart's axis (with a note in the caption).

\newpage

# `main.py` — Aliyah Pompa

**Standards claimed:** S2: the printed limitation message below, and the 18–65 age limit.

## Annotate

```python
def ask_choice(question, choices):
    while True:
        answer = input(f"{question} {choices}: ").strip().lower()
        if answer in choices:
            return answer
        print("  Please type one of the choices exactly.")
```

The `while True` loop keeps asking until the answer is one the tables actually have. `.strip().lower()` means "Yes " still works. This matters because `lookup()` crashes if it gets a group that's not in the table.

```python
age = ask_number("Your age", 18, 65)
```

The age limit comes straight from the data: Sun et al. only studied 18–65-year-olds, so we refuse to guess outside that range instead of quietly putting a 70-year-old in the 46–65 group.

```python
print("\nThis is an average of group rates from two studies of adults in China,")
print("not a medical prediction. See assumptions.py for what the model ignores.")
```

Every run ends with the model's limits, so a user doesn't read the index as a diagnosis.

## Verify

| check | I expected | code gave | ? |
|---|---|---|---|
| Run with Person A's answers | index 26.07%, risk factors smoking and drinking, after 25.32% | same | pass |
| Type "maybe" for smoking | asks again | asks again | pass |
| Type age 70 | asks again | asks again | pass |
| Type "abc" for pet years | asks again (no crash) | asks again | pass |
| `figures/my_result.png` is saved | file appears | file appears | pass |

## AI audit

*[Edit this to match your own exchange.]* **Asked** (Claude Opus 5.5, Dec 2 2026): to rebuild `main.py` so it fits our project. **The earlier version** used `argparse` with command-line flags like `--pet-years 3`. **Critique:** we hadn't learned `argparse` in class and couldn't explain it in the defense, and a user has to know all the flag names. **Changed:** switched to `input()` questions with simple `while` loops that we could explain line by line.

\newpage

# `build_factor_table.py` — Haley Eder

**Standards claimed:** S2: the choice to use the paper's table over its text, and keeping the pet data's different scale in the `source` column (Provenance; Annotate below).

## Annotate

```python
("Occupation", "Famer"): ("occupation", "farmer"),
```

The `SUN_LABELS` dictionary translates the paper's labels into ours. The paper spells farmer "Famer," so we kept their spelling on the left so it matches the copied table exactly. If we'd "fixed" it, the lookup would fail.

```python
pct = n_insomnia / n_total * 100          # e.g. 73 / 212 * 100 = 34.43
```

Tang et al. give counts, not percentages, so we compute them. Storing counts in the CSV instead of percentages means anyone can check the division.

```python
"source": f"Tang 2026 {tang['where_in_paper'][i]}: "
          f"{n_insomnia}/{n_total} (AIS>6)",
```

Every row records exactly where it came from and which sleep scale it used. The "(AIS>6)" label is how the pet-scale mismatch (a Standard S2 assumption) stays visible in the data itself.

## Verify

| check | I expected | code gave | ? |
|---|---|---|---|
| Number of groups: 3 + 2 + 7 + 2 + 2 + 4 | 20 | 20 | pass |
| New pet owners: 73 / 212 × 100 | 34.43 | 34.43 | pass |
| Non-owners: 231 / 717 × 100 | 32.22 | 32.22 | pass |
| Spot-check 3 Sun rows against the paper (smoking yes, students, women) | 29.30, 24.31, 28.27 | 29.30, 24.31, 28.27 | pass |
| `check_table` rejects a duplicate row | error | error | pass |

A check that needed a decision: Sun et al.'s text says professionals have 20.25% poor sleep, but Table 1 says 30.25% (and women: 28.87% vs 28.27%). We decided to trust the table (the text looks like a typo) and wrote the difference down in the README.

## AI audit

*[Edit this to match your own exchange.]* **Asked** (Claude, Nov 2026): to write a README for the repo. **Came back:** a README that said our data lived in `data/`, that a `build_factor_table.py` and `cross_check.py` existed, and that there were "23 checks." **Critique:** none of those files existed in our repo at the time, so a stranger following it would have hit errors right away. **Changed:** we actually wrote `build_factor_table.py`, moved the data into `data/`, and rewrote the README so every file and command in it exists and runs.

\newpage

# `test_sleep_model.py` — Haley Eder

**Standards claimed:** S2: `test_never_suggests_unchangeable_factors` and `test_leave_one_out_by_hand` check two S2 rulings in code.

## Annotate

```python
hand = (24.12 + 25.85 + 24.31 + 29.30 + 28.11 + 24.73) / 6
assert abs(risk_index(load_table(), user) - hand) < TOL
```

The expected value is typed in from the table by hand, not computed by the same code we're testing. Otherwise the test would just check the code against itself. `TOL = 1e-6` is there because decimals like 26.07 can't be stored exactly.

```python
def test_age_boundaries():
    assert age_bracket(25) == "18-25"
    assert age_bracket(26) == "26-45"
```

Bugs usually hide at the edges, so we test both sides of every cut-off (25/26 and 45/46), plus 18 and the pet cut-offs 3 and 3.1 years.

```python
def test_never_suggests_unchangeable_factors():
    ...
    assert list(changes.keys()) == ["smoking", "drinking"]
```

Person B is in a worse-than-average group for *every* factor, so if the model was ever going to suggest changing age or job, it would be here.

## Verify

| check | I expected | code gave | ? |
|---|---|---|---|
| `python -m pytest -q` | 11 passed | 11 passed | pass |
| Break the code on purpose: change `age <= 25` to `age < 25` | `test_age_boundaries` fails | fails | pass |
| Break the code on purpose: add "occupation" to `CHANGEABLE` | `test_never_suggests...` fails | it fails, and 2 other tests too | pass |
| Run the file without pytest: `python test_sleep_model.py` | "All 11 checks passed" | same | pass |

## AI audit

*[Edit this to match your own exchange.]* **Asked** (Claude, Nov 2026): to write tests for the model. **Came back:** a test that checked the improvement as `score(after) - score(before) - 4.5/6`, with 4.5 just typed in. **Critique:** "4.5" was a magic number with no explanation; we couldn't tell where it came from without redoing the math. **Changed:** wrote the gaps out in a comment (29.30 − 26.34 = 2.96, 28.11 − 26.57 = 1.54, sum 4.50) so the expected 0.75 can be checked from the table.

\newpage

# `assumptions.py` — Giselle Saucedo

**Standards claimed:** **S2: this whole file is our Standard S2 evidence**: the `ASSUMPTIONS` table (also in Specify), and the three checks below that test whether each assumption is reasonable. Also the Report's "Scope, limitations" paragraph and Figure 3.

## Annotate

```python
{"assumption": "Pet data uses a different sleep scale (AIS>6, adults 60+) "
               "than the rest (PSQI>5, adults 18-65)",
 "ruling": "INCLUDE, but flag it",
```

Each assumption has a ruling (include / ignore) and a reason. Writing them in code, not just in the report, means `python assumptions.py` prints exactly what the model assumes, and anyone changing the model sees them.

```python
for left_out in FACTORS:
    kept = [f for f in FACTORS if f != left_out]
    changes[left_out] = risk_index(table, user, kept) - full
```

Leave-one-out: recompute the index without each factor and see how much it moves. If one factor moved it a lot, our "equal weights" and "include the pet data" assumptions would matter a lot. `worst_leave_one_out` repeats this for all 672 possible people.

```python
rank_pct = merged["poor_quality_prevalence_pct"].rank()
rank_psqi = merged["psqi_mean"].rank()
return np.corrcoef(rank_pct, rank_psqi)[0, 1]
```

Our model uses "% of people with PSQI > 5," but that's a yes/no cut-off, not the average sleep score. This checks whether the two put the 7 occupations in the same order. Correlating the *ranks* (a Spearman correlation) only asks "same order?", not "same size?".

## Verify

| check | I expected | code gave | ? |
|---|---|---|---|
| Person A, leave pet out by hand: 26.338 − 26.07 | +0.27 | +0.27 | pass |
| Largest leave-one-out change over all 672 people | under 1.5 points (our guess) | **1.54** (pet, for a new pet owner) | fail |
| Rank correlation, % poor sleepers vs mean PSQI | close to +1 | 0.96 | pass |
| Factor spread for drinking: 28.11 − 26.57 | 1.54 | 1.54 | pass |

The failed check: our first wording of the assumptions table said leaving out any factor changes the index by "under 1.5 points." That was based on one example person. When we ran it for all 672 people, a new pet owner with otherwise low-risk answers moved by 1.54 points. The conclusion is the same (no single factor dominates), but we fixed the wording to "at most 1.54 points" and added `worst_leave_one_out` so the claim is checked for everyone.

![](../figures/figure3.png){width=80%}

**Figure 3.** Change in Person A's risk index when each factor is left out of the average. Every change is under 0.7 points, so no single factor (including the pet data from a different study) decides Person A's result.

## AI audit

*[Edit this to match your own exchange.]* **Asked** (Claude Opus 5.5, Dec 2 2026): to write the assumptions table with a reason for each ruling. **Came back:** "leave_one_out() shows no single factor moves the index by more than about 1.5 points." **Critique:** that number came from one example person, not everyone. **Changed:** asked for a check over every possible person, which gave 1.54, and updated the table to state the real maximum.

\newpage

# `plotting.py` — Giselle Saucedo

**Standards claimed:** S2: Figure 2 is how we judged which factors are worth including (Report, Figure 2 caption).

## Annotate

```python
ax.set_ylim(20, 33)   # zoomed in so the small differences are visible
```

On a 0–100 axis, a 0.75-point drop is invisible. We zoomed in, but a cut-off axis can exaggerate differences, so Figure 1's caption says the axis starts at 20%.

```python
fig.savefig(filename, dpi=200, bbox_inches="tight", facecolor="white")
```

Figures are saved from code at 200 dpi with a white background, as the course requires, not screenshotted.

```python
COLORS = {"age": "tab:blue", "gender": "tab:orange", ...}
```

Each factor keeps the same color in Figures 2 and 3, so a reader can match "pet" across both.

## Verify

| check | I expected | code gave | ? |
|---|---|---|---|
| Bar heights in Figure 1 match `risk_index` for A, B, C | 26.07, 29.58, 26.69 | same | pass |
| Figure 2 has 20 bars | 20 | 20 | pass |
| Every label and value readable at print size | readable | legend covered B's "29.58" label | fail → fixed |
| Figure 3 labels fit inside the plot | fit | "−0.65" touched the bottom edge | fail → fixed |

Two failed checks: in the first draft of Figure 1 the legend sat on top of Person B's bar label, so we moved it to the upper right and raised the axis to 33. In Figure 3 the bottom label was cut off, so we added `ax.margins(y=0.15)`.

## AI audit

*[Edit this to match your own exchange.]* **Asked** (Claude Opus 5.5, Dec 2 2026): for a before/after bar chart for three example people. **Came back:** a chart with the legend in the upper left, covering Person B's "29.58" value. **Critique:** the most important number on the chart was unreadable, which fails "every figure readable on its own." **Changed:** moved the legend, gave the axis more room, and re-checked the saved PNG rather than the pop-up window.
