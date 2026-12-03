#Spec History

**2026-19-11 The Spec (Claude Sonnet 5.5, Claude Code)** 

Inputs (user): 
Age (18-25,25-45,45-65)
Gender (men, women)
Occupation (government, professional such as lawyers doctors etc, farmer, industrial/construction, business/service worker, student, other)
Smoking (yes or no)
drinking (yes or no)
Pet ownership(yes or no) 
Time of pet ownership (years)



Outputs:
Predicted sleep quality now
Suggestions of changes to improve sleep quality (which categories)
Graph of comparison of before and after changes

Notes:
PSQI > 5 and AIS > 6 indicate poor sleep/insomnia risk based on study definitions 

Standards to incorporate: 
S2: Decide what to include and what to ignore: identify a model’s assumptions and judge whether they’re reasonable for the situation. 


I'd like Python code that takes our data and correlates certain factors with sleep quality then gives the user their current predicted sleep quality based on what factors they input, and which factors they can change to improve their sleep quality. Use this link: https://pmc.ncbi.nlm.nih.gov/articles/PMC4363513/, table 1 and table 3 to retreive all data. 

Model: Planar bicircular model: Earth at the origin of an Earth-centered frame, the Moon and the Sun each on prescribed circular orbits in the same plane. The spacecraft feels Earth, Moon, and Sun gravity. Include the indirect terms (the Sun's and Moon's acceleration of Earth), since the frame is centered on Earth. Use km and s.

Mission. Start in a 200 km circular low Earth orbit, with a single tangential departure burn. The goal is a 100 km circular lunar orbit. Capture Δv = speed relative to the Moon at closest approach minus circular speed at 100 km altitude. Count a trajectory as "captured" if its two-body energy relative to the Moon stays negative for at least one lunar orbit. Log departure Δv, capture Δv, total Δv, and time of flight for every run.

Numerics. scipy.integrate.solve_ivp with tight tolerances.

Plots. (a) (b) A capture map: departure speed vs. phase, colored by capture Δv. (c) Total Δv vs. time of flight for all successful runs.

Please propose a plan and file structure before writing code. Keep the physics in small, separate functions that I can test by hand.


---

**2026-12-02 Rewrite before submission (Claude Opus 5.5, Claude Code)**

What we asked for: keep our main idea (six inputs, look up % poor sleep from Sun 2015 and Tang 2026, average into one number, suggest the changeable habits, before/after plot), but rebuild the repo so it fits the course guidelines, is simple enough for us to explain, and clearly shows Standard S2.

Note on the 2026-11-19 prompt above: the "Model / Mission / Numerics / Plots" paragraphs about the bicircular Earth-Moon model were pasted from the course's ballistic-capture example by mistake. They were never part of our project.

Changes to the spec since the proposal:
- Output renamed from "predicted sleep quality" to "poor-sleep risk index (%)", lower is better. An earlier version printed 100 minus the average and called it a "sleep quality index", which hid what the number means.
- Risk factor rule: your group's % is above the plain average of that factor's groups (the proposal said "check for the lowest numbers").
- Only smoking and drinking get suggestions. We decided NOT to suggest getting a pet, because new owners (<1 yr) do worse than non-owners in Tang et al.
- Age limited to 18-65 (the Sun et al. range). Pet years split into Tang et al.'s groups: none, <1, 1-3, >3 years.
- Added assumptions.py (Standard S2): an assumptions table plus three checks (leave-one-out for all 672 people, spread of each factor, rank correlation of % poor sleepers vs mean PSQI).
- Inputs come from input() questions instead of command-line flags, to keep main.py simple.
- Cut from the proposal: the Kaggle "Sleep Health and Lifestyle" dataset (stress, activity, weight). See the report, "What we cut, and why".

Files: build_factor_table.py, sleep_model.py, assumptions.py, plotting.py, main.py, test_sleep_model.py; data in data/.
