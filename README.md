# Sleep Predictions: what's keeping you from sleeping better?

**Team:** Aliyah Pompa, Haley Eder, Giselle Saucedo · MCEN 1030, Fall 2026

You answer six questions about yourself (age, gender, job, smoking, drinking, pet ownership). For each answer we look up **the percentage of people in that group who report poor sleep**, from two published studies. Your **poor-sleep risk index** is the average of those six percentages (lower is better). Then we tell you which groups put you above average, and which habits you can actually change.

- **Predict:** average your six group percentages.
- **Flag:** a factor is a risk factor if your group is above that factor's average.
- **Suggest:** only for habits you can change (smoking, drinking): switch to the better group and see your new index.

## Results

![before and after](figures/figure1.png)

| person | risk index now | after quitting smoking and drinking |
|---|---|---|
| A: 20, man, student, smokes, drinks, pet 3 yrs | 26.07% | 25.32% |
| B: 50, woman, industrial worker, smokes, drinks, no pet | 29.58% | 28.83% |
| C: 35, woman, professional, no smoking or drinking, pet 5 yrs | 26.69% | 26.69% (nothing to change) |

Quitting both smoking and drinking always lowers the index by exactly 0.75 points: (2.96 + 1.54) / 6. The factors you can't change (age, job, pets) have bigger gaps between groups (see `figures/figure2.png`).

## Standard S2: what we included, what we ignored

Our model makes big simplifications (raw group rates, equal weights, a pet study that uses a different sleep scale and older adults, data from China). `assumptions.py` lists every one with our ruling and why, then **tests** those judgements: it leaves each factor out for all 672 possible people (no factor moves the index by more than 1.54 points), and checks that "% poor sleepers" ranks jobs the same way as average sleep score (rank correlation 0.96). Run `python assumptions.py` to see it.

## The code

| file | what it does |
|---|---|
| `main.py` | **start here**: asks your six answers, prints your result, saves `figures/my_result.png` |
| `build_factor_table.py` | turns the hand-copied paper tables into `data/factor_table.csv` |
| `sleep_model.py` | the model: groups, look-ups, risk index, risk factors, suggestions |
| `assumptions.py` | Standard S2: the assumptions table and the checks that test it |
| `plotting.py` | draws the three report figures for three example people |
| `test_sleep_model.py` | 11 hand checks (run with pytest) |

## Running it

```
python -m venv .venv
.venv/bin/pip install -r requirements.txt     # Windows: .venv\Scripts\pip ...
python build_factor_table.py    # makes data/factor_table.csv (already included)
python -m pytest -q             # 11 hand checks
python assumptions.py           # Standard S2 checks
python plotting.py              # report figures -> figures/figure1-3.png
python main.py                  # answer the questions yourself
```

Packages: pandas, numpy, matplotlib, pytest (`requirements.txt`). All data is in `data/`; nothing is downloaded. Run every command from the top folder of the repository.

## Where the data comes from

- **Age, gender, occupation, smoking, drinking:** Sun W, Yu Y, Yuan J, Li C, Liu T, Lin D, Lau A, Zhong C, Xu T, Shan G. (2015), "Sleep Duration and Quality among Different Occupations: China National Study," *PLoS ONE* 10(3): e0117700, doi:10.1371/journal.pone.0117700, Table 1, column "Poor quality prevalence" (PSQI > 5). https://pmc.ncbi.nlm.nih.gov/articles/PMC4363513/ Copied into `data/sun2015_table1.csv`; Table 2 (mean PSQI by job) into `data/sun2015_table2.csv`.
- **Pet ownership and years owned:** Tang Y, Zhu N, Jin M, Ren Z, Lu J, Xu L, Xie L, Pan J. (2026), "Pet ownership, pet-related characteristics, and sleep quality among older adults in China: a nationwide cross-sectional study," *Frontiers in Veterinary Science* 12: 1721332, doi:10.3389/fvets.2025.1721332, Table 1 (non-owners) and Table 3 (years owned), insomnia = Athens Insomnia Scale > 6. https://pmc.ncbi.nlm.nih.gov/articles/PMC12908031/ Copied into `data/tang2026_pet.csv`.
- Tang et al.'s "Insomnia N (%)" column is a percent of the insomnia group, so we compute each group's rate from the counts (e.g. 73 / 212 = 34.43%). Its Table 3 insomnia counts add to 185, one more than Table 1's 184; this moves a rate by under 0.3 points.
- Where a paper's text and table disagree (Sun et al. text: professionals 20.25%, women 28.87%; Table 1: 30.25%, 28.27%) we used the table.

This is an average of group rates, **not** a probability or a medical prediction.

## Spec history

See `spec_history.md`.
