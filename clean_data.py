"""
clean_data.py  -  THE ENGINE of our project.

Car analogy: the CSV file is raw fuel. This file is the engine that turns it
into clean power. Every other file (notebooks, charts, website) plugs into
this engine, so everyone drives with exactly the same numbers.

Run it on its own to test-drive it:   python clean_data.py
"""

import pandas as pd   # borrow the pandas toolbox; "pd" is its nickname

# SETTINGS (capital letters = values we set once and don't change while running)
CSV_PATH = "data/BC_Census_2016_data.csv"
SMALL_SAMPLE_LIMIT = 100   # areas with fewer renter households than this are unreliable


def load_clean_data(path=CSV_PATH):
    """Read the CSV and return one clean table (a DataFrame)."""
    # 1. Pour the fuel in: read the CSV into a table. Rows = areas, columns = measurements.
    df = pd.read_csv(path)

    # 2. Swap long, confusing column names for short ones: {"old name": "new name"}
    df = df.rename(columns={
        "shelt_rent_30plus_rate": "stress",       # % of renters paying 30%+ of income
        "shelt_rent_subsidized_rate": "help",     # % of renters in subsidized housing
        "shelt_rent_mo_cost_median": "rent",      # median monthly rent, $
        "income_total_median": "income",          # median income of all residents, $
        "shelt_rent_n_households": "renters",     # number of renter households
    })

    # 3. Flag tiny areas. This asks EVERY row "fewer than 100 renters?" at once
    #    and stores True/False in a new column. Like a warning light per area.
    df["small_sample"] = df["renters"] < SMALL_SAMPLE_LIMIT

    # 4. Safety checks (tripwires). If any is false, the program stops loudly
    #    instead of quietly giving everyone wrong numbers.
    assert df.shape[0] == 215, "Expected 215 areas"
    assert df["pha"].nunique() == 5, "Expected 5 health regions"
    assert df.isna().sum().sum() == 0, "Found blank cells"

    return df   # hand the clean table back to whoever asked for it


def add_gap_score(df):
    """Add a 'gap' column: positive = more need than help. Prototype formula v0.2."""
    # Only score areas with enough data. "~" means NOT. .copy() = work on a copy.
    reliable = df[~df["small_sample"]].copy()

    # rank(pct=True) = where an area sits among all others (0 to 1), like a class rank
    stress_rank = reliable["stress"].rank(pct=True) * 100
    low_income_rank = (1 - reliable["income"].rank(pct=True)) * 100   # flipped: poorer = higher
    need = (stress_rank + low_income_rank) / 2
    need_rank = need.rank(pct=True) * 100
    help_rank = reliable["help"].rank(pct=True) * 100

    reliable["gap"] = (need_rank - help_rank).round(0)

    # Glue the gap column back onto all 215 rows by matching area names (like VLOOKUP).
    # Tiny areas get an empty gap on purpose: no reliable data, no score.
    return df.merge(reliable[["chsa", "gap"]], on="chsa", how="left")


def bc_medians(df):
    """The B.C. 'typical area' for each measure: our benchmark for every comparison."""
    return df[["stress", "help", "rent", "income"]].median()


# This part only runs when you run THIS file directly (a test drive),
# not when another file imports the engine.
if __name__ == "__main__":
    df = load_clean_data()
    print("Table size (rows, columns):", df.shape)
    print(df["small_sample"].sum(), "small-sample areas")
    df = add_gap_score(df)
    print("Top 3 gap areas:")
    print(df.sort_values("gap", ascending=False)[["chsa", "gap"]].head(3).to_string(index=False))
    print("B.C. medians:")
    print(bc_medians(df).to_string())
