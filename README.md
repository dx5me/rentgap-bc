# RentGap BC

**Is rent help in British Columbia going where renters need it most?**

COMP 115 · Project 2 (Data Visualization) · Capilano University · December 2026
**Team:** Deepak Singh · Aman · Harprabhjot Kaur · Evgeniia

> **Start here:** [`housing.ipynb`](housing.ipynb) is our final report notebook. It contains both tasks, all four charts, our written answers, a recommendation and our limitations, and it runs top to bottom without errors.

## Summary

- **18 of B.C.'s 215 Community Health Service Areas** have more than half of renters paying 30% or more of their income on shelter. As a group they are *not* under-helped (median subsidy rate 11.95% vs the B.C. median of 11.0%), but **5 fall below the median**. Two of those, **Sunshine Coast Rural** (4.6%) and **Gabriola Island** (9.7%), also have below-median incomes: their subsidy rates look too low.
- **Subsidy rates do not differ significantly across the five health regions** (Kruskal–Wallis H = 4.88, p = 0.300). But need does: Interior and Vancouver Island have about 26 subsidized households for every 100 stretched households, against 34 in Northern.
- **Recommendation:** target help by area, not by region. The gaps sit inside regions, not between them.

## The questions (Appendix A)

1. **Task 1.** Which CHSAs have more than 50% of renters spending 30%+ of income on shelter? Given their incomes and rents, are their subsidy rates appropriate?
2. **Task 2.** Do subsidy rates differ across the five Provincial Health Authorities?

## Data

2016 Census of Population, B.C. Community Health Service Areas (`data/BC_Census_2016_data.csv`, provided with Appendix A): 215 areas in 5 health regions, no missing values.

| Census column | Our name | Meaning |
|---|---|---|
| `shelt_rent_30plus_rate` | `stress` | % of renter households spending 30%+ of income on shelter ("stretched") |
| `shelt_rent_subsidized_rate` | `help` | % of renter households in subsidized housing ("helped") |
| `shelt_rent_mo_cost_median` | `rent` | Median monthly shelter cost for renters ($) |
| `income_total_median` | `income` | Median total income of all residents ($) |
| `shelt_rent_n_households` | `renters` | Number of renter households |
| `pha` | `pha` | Provincial Health Authority (region) |

**Cleaning decisions** (all in [`clean_data.py`](clean_data.py)):
- Columns are renamed to short names; the raw file is never modified.
- **8 areas with fewer than 100 renter households** are flagged as small samples: their rates are unstable, so they are excluded from statistical tests and scoring (207 areas remain). Task 2 is re-run with all 215 areas as a robustness check.
- Integrity checks (`assert`) stop the program if the data is not 215 rows, 5 regions and free of blanks.
- **Benchmark:** B.C. medians across the 215 areas (stress 40.5%, help 11.0%, rent $951/month, income $33,131/year). We use medians because a few extreme areas, such as the Downtown Eastside at 54.7% help, would distort a mean.

## Method

**Task 1** ([`task1.ipynb`](task1.ipynb))
1. Filter areas with stress > 50% (18 areas; Lillooet and Gibsons at exactly 50.0% are excluded).
2. Compare each area's subsidy rate with the B.C. median (5 fall below).
3. Judge "appropriate" by also comparing rent and income with the B.C. medians.
4. Rank need against help with a **gap score**: percentile rank of need (mean of the stress rank and the inverted income rank) minus the percentile rank of help.
5. Measure how closely help follows stress (Pearson correlation).

**Task 2** ([`task2.ipynb`](task2.ipynb))
1. Compare subsidy rates by region (count, median, mean, spread; box plot).
2. Test for differences with **Kruskal–Wallis**, after **Levene's test** showed unequal spreads (W = 6.27, p < 0.001), which violates an ANOVA assumption. ANOVA is reported for comparison.
3. Re-run with all 215 areas to check the result is robust.
4. Convert both rates to household counts (rate × renter households) and compare **subsidized households per 100 stretched households** by region.

## Results

### Task 1: the high-stress areas

![Chart A: subsidy rate in the 18 high-stress areas](outputs/chart_a.png)

| Area (below-median help) | Region | Stretched | Helped | Rent / month | Income | Gap score |
|---|---|---:|---:|---:|---:|---:|
| **Sunshine Coast Rural** | Vancouver Coastal | 51.8% | 4.6% | $1,020 | $32,010 | 77 |
| Shaughnessy / Arbutus Ridge / Kerrisdale | Vancouver Coastal | 50.2% | 5.5% | $1,414 | $35,118 | 60 |
| **Gabriola Island** | Vancouver Island | 52.1% | 9.7% | $768 | $26,831 | 56 |
| Gordon Head / Shelbourne | Vancouver Island | 52.9% | 8.3% | $1,200 | $34,849 | 50 |
| North Vancouver DM - West | Vancouver Coastal | 51.1% | 9.0% | $1,503 | $39,879 | 21 |
| *B.C. median* | *All 215 areas* | *40.5%* | *11.0%* | *$951* | *$33,131* | |

- The 18 high-stress areas are all in three regions: Vancouver Island (9), Vancouver Coastal (8) and Interior (1).
- Help barely follows stress: correlation 0.165 across the 207 reliable areas (0.269 with all 215).
- **Answer:** for most high-stress areas, subsidy rates are roughly appropriate. For **Sunshine Coast Rural** and **Gabriola Island** they are not: high stress, below-median income and below-median help. For the three higher-income areas the case is weaker.

![Chart B: rent stress vs rent help](outputs/chart_b.png)

### Task 2: the five health regions

![Chart C: subsidy rate by health region](outputs/chart_c.png)

| Region | Areas | Median rent | Median income | Stretched (median) | Helped (median) | Helped per 100 stretched |
|---|---:|---:|---:|---:|---:|---:|
| Fraser | 42 | $1,009 | $33,440 | 40.7% | 10.2% | 28.9 |
| Interior | 41 | $849 | $30,818 | 42.1% | 11.6% | 26.2 |
| Northern | 33 | $815 | $36,223 | 30.0% | 9.2% | 34.4 |
| Vancouver Coastal | 44 | $1,236 | $32,313 | 43.7% | 12.1% | 30.0 |
| Vancouver Island | 47 | $959 | $33,869 | 43.4% | 9.9% | 26.5 |

| Test (207 reliable areas) | Statistic | p-value |
|---|---:|---:|
| Kruskal–Wallis | H = 4.88 | **0.300** |
| ANOVA | F = 2.24 | 0.066 |
| Levene (equal spreads) | W = 6.27 | < 0.001 |
| Kruskal–Wallis, all 215 areas | H = 6.15 | 0.188 |

- **No significant difference** between regions at the 0.05 level, and the result holds with all 215 areas.
- Northern has the lowest median help, but also the lowest rent, the highest income and the lowest stress, so its low help fits its lower need.
- Every region subsidizes 11.6–13.6% of its renters, but help per stretched household is lowest in **Interior and Vancouver Island**.
- **Answer:** help is spread evenly across regions, but need is not; the gaps are inside regions.

![Chart D: rent stress vs rent help by region](outputs/chart_d.png)

## Recommendation

1. Raise support first in **Sunshine Coast Rural** and **Gabriola Island**.
2. Look next at **Vancouver Island** and **Interior**, which have the fewest subsidized homes per stretched household.
3. **Target by area, not by region:** a region-wide formula would miss the gaps we found.

## Limitations

- The data is from 2016; rents have risen substantially since, so current gaps are likely larger.
- Income covers all residents, not only renters, so renters' affordability is likely worse than shown.
- Results describe areas, not individual households.
- A gap between stress and help shows where to look, not what caused it.
- Household counts in Task 2 are reconstructed from rounded percentages, so they are estimates.

## Interactive website

`app.py` is a Streamlit dashboard built on the same `clean_data.py` functions, so it always matches the notebooks. It has four tabs:
- **Dashboard:** pick any area and see it on the stress-vs-help chart.
- **Hotspots:** Task 1.
- **Regions:** Task 2.
- **Find help:** check a rent against the 30% affordability line.

The written answers shown on the site are read directly from the notebooks.

## How to reproduce

Requires Python 3.10+ (tested on 3.14).

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt ipykernel
python test_clean_data.py          # 7 data tests
python check_ready.py housing.ipynb   # re-runs the final notebook from scratch
streamlit run app.py               # opens the website at http://localhost:8501
```

## Quality checks

- **[`test_clean_data.py`](test_clean_data.py):** 7 tests on the cleaned data (table size, small-sample count, units, 18 high-stress areas, B.C. medians, top gap score, no scores for small areas).
- **[`check_ready.py`](check_ready.py):** re-runs a notebook from a cold start and checks key results (`len(high) == 18`, `len(underserved) == 5`, 5 region groups), that charts were saved, and that no answer blanks remain.
- All three notebooks pass both.

## Repository structure

| File | Purpose |
|---|---|
| [`housing.ipynb`](housing.ipynb) | **Final report notebook** (both tasks, recommendation, limitations) |
| [`task1.ipynb`](task1.ipynb), [`task2.ipynb`](task2.ipynb) | Working notebooks for each task |
| [`clean_data.py`](clean_data.py) | Loading, cleaning, validation, gap score, B.C. medians |
| [`test_clean_data.py`](test_clean_data.py) | Data tests |
| [`check_ready.py`](check_ready.py) | Notebook checker used before merging |
| [`app.py`](app.py), [`charts.py`](charts.py), [`theme.py`](theme.py) | Website: page, interactive Plotly charts, styling |
| [`.streamlit/config.toml`](.streamlit/config.toml) | Website colours and fonts |
| `data/` | Raw census data (unmodified) |
| `outputs/` | Charts A–D saved by the notebooks |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How the team worked together (setup, Git workflow, checks) |

## Tools

Python, pandas, SciPy, Matplotlib, Plotly, Streamlit, Jupyter, Git and GitHub.
