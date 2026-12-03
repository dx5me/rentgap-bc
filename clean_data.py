"""
clean_data.py  -  loads, cleans and validates the census data for the whole project.

Every notebook and the website import these functions, so all results come from
one cleaned table:
    load_clean_data()  read the CSV, rename columns, flag small areas, run integrity checks
    add_gap_score()    add a need-versus-help ranking for areas with 100+ renter households
    bc_medians()       B.C. median stress, help, rent and income (the benchmark)

Run directly for a quick summary:   python clean_data.py
"""

import pandas as pd

# Settings
CSV_PATH = "data/BC_Census_2016_data.csv"
SMALL_SAMPLE_LIMIT = 100   # areas with fewer renter households than this are unreliable


def load_clean_data(path=CSV_PATH):
    """Read the CSV and return one clean table (a DataFrame)."""
    # 1. Read the CSV: one row per Community Health Service Area (CHSA).
    df = pd.read_csv(path)

    # 2. Rename the census columns we use to short names.
    df = df.rename(columns={
        "shelt_rent_30plus_rate": "stress",       # % of renters paying 30%+ of income
        "shelt_rent_subsidized_rate": "help",     # % of renters in subsidized housing
        "shelt_rent_mo_cost_median": "rent",      # median monthly rent, $
        "income_total_median": "income",          # median income of all residents, $
        "shelt_rent_n_households": "renters",     # number of renter households
    })

    # 3. Flag areas with too few renter households for reliable rates.
    df["small_sample"] = df["renters"] < SMALL_SAMPLE_LIMIT

    # 4. Integrity checks: stop immediately if the input data is not as expected.
    assert df.shape[0] == 215, "Expected 215 areas"
    assert df["pha"].nunique() == 5, "Expected 5 health regions"
    assert df.isna().sum().sum() == 0, "Found blank cells"

    return df


def add_gap_score(df):
    """Add a 'gap' column: positive = more need than help. Only areas with 100+ renter households are scored."""
    # Score reliable areas only (~ negates the flag); copy to avoid modifying df.
    reliable = df[~df["small_sample"]].copy()

    # Percentile ranks (0-100). Need = mean of the stress rank and the low-income rank.
    stress_rank = reliable["stress"].rank(pct=True) * 100
    low_income_rank = (1 - reliable["income"].rank(pct=True)) * 100   # inverted: lower income = higher need
    need = (stress_rank + low_income_rank) / 2
    need_rank = need.rank(pct=True) * 100
    help_rank = reliable["help"].rank(pct=True) * 100

    reliable["gap"] = (need_rank - help_rank).round(0)

    # Join the scores back onto all 215 areas; small-sample areas get NaN by design.
    return df.merge(reliable[["chsa", "gap"]], on="chsa", how="left")


def bc_medians(df):
    """The B.C. 'typical area' for each measure: our benchmark for every comparison."""
    return df[["stress", "help", "rent", "income"]].median()


# Quick summary when run directly: python clean_data.py
if __name__ == "__main__":
    df = load_clean_data()
    print("Table size (rows, columns):", df.shape)
    print(df["small_sample"].sum(), "small-sample areas")
    df = add_gap_score(df)
    print("Top 3 gap areas:")
    print(df.sort_values("gap", ascending=False)[["chsa", "gap"]].head(3).to_string(index=False))
    print("B.C. medians:")
    print(bc_medians(df).to_string())
