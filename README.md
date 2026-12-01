# RentGap BC

**Is rent help in B.C. going where it's needed?**
COMP 115 · Project 2 · Capilano University · Team: Deepak Singh (DX5), Harprabhjot Kaur, [add the other two names]

Using 2016 Census data for B.C.'s 215 Community Health Service Areas, we:
1. find the areas where more than half of renters spend 30%+ of income on shelter, and check whether their subsidy rates make sense (Task 1)
2. test whether subsidy rates differ across the five health regions (Task 2)
3. show it all in an interactive website built in Python

## How to run it
Teammates: start with **[TEAM_QUICKSTART.md](TEAM_QUICKSTART.md)**.

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt ipykernel
python clean_data.py          # load and check the data
python test_clean_data.py     # check everything is still right
streamlit run app.py          # open the website
```

## What's in here
| File | What it does |
|---|---|
| `data/BC_Census_2016_data.csv` | Raw census data (don't edit) |
| `clean_data.py` | Loads and cleans the data, adds the gap score. Everything imports this. |
| `test_clean_data.py` | Checks the cleaned data still matches known values |
| `task1.ipynb` | Task 1 analysis and charts |
| `task2.ipynb` | Task 2 analysis, charts and statistical test |
| `charts.py` | Shared interactive charts |
| `app.py` | The Streamlit website |
| `theme.py` | The website's look: layout styling, ticker, custom pointer |
| `.streamlit/config.toml` | Website colours and fonts |
| `housing.ipynb` | The final merged notebook (what we submit) |
| `check_ready.py` | Inspects a notebook and says if it's ready to merge |
| `TEAM_QUICKSTART.md` | Step-by-step start guide for teammates |

## Findings
- **Task 1:** 18 areas have more than half of renters paying 30%+ of income on shelter. As a group they get slightly above-median help (11.95% vs the B.C. median of 11.0%), but 5 get below-median help. Sunshine Coast Rural (4.6%) and Gabriola Island (9.7%) stand out: high stress, below-median income, low help. Help barely follows stress (correlation 0.17 across reliable areas).
- **Task 2:** subsidy rates don't differ significantly across the five health regions (Kruskal–Wallis p = 0.30; the result holds with all 215 areas). Every region subsidizes about 12–14% of its renters, but Vancouver Island and Interior have the fewest subsidized households per 100 stretched households (about 26, against 34 in Northern).
- **Recommendation:** target help by area, not by region. Start with Sunshine Coast Rural and Gabriola Island, then look at Vancouver Island and Interior.

## Limitations
- The data is from 2016; rents have risen a lot since.
- 8 areas with fewer than 100 renter households are not scored.
- Income figures cover all residents, not only renters.
- A gap between need and help is not proof of what caused it.
