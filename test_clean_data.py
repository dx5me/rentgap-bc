"""
test_clean_data.py  -  THE PRE-DRIVE SAFETY CHECK.

Car analogy: before a race, the pit crew checks tires, brakes and fuel.
These tests check that the engine (clean_data.py) still gives the numbers
we know are right. Run it after ANY change to clean_data.py:

    python test_clean_data.py

All green ticks = safe to drive. A red cross = something broke; fix it first.
"""

from clean_data import load_clean_data, add_gap_score, bc_medians


def test_table_size():
    df = load_clean_data()
    assert df.shape == (215, 13), f"Expected (215, 13), got {df.shape}"


def test_small_sample_count():
    df = load_clean_data()
    assert df["small_sample"].sum() == 8, "Expected 8 small-sample areas"


def test_rates_are_percent_not_fraction():
    # Rates are stored like 51.8, not 0.518. If this fails, every "> 50" filter is wrong.
    df = load_clean_data()
    assert df["stress"].max() > 1, "stress looks like a fraction, not a percent"


def test_high_stress_count():
    df = load_clean_data()
    assert (df["stress"] > 50).sum() == 18, "Expected 18 areas over 50% stress"


def test_bc_medians():
    m = bc_medians(load_clean_data())
    assert m["stress"] == 40.5 and m["help"] == 11.0, f"Medians changed: {m.to_dict()}"


def test_gap_score_top_area():
    df = add_gap_score(load_clean_data())
    top = df.sort_values("gap", ascending=False).iloc[0]
    assert top["chsa"] == "Sunshine Coast Rural" and top["gap"] == 77, "Gap score changed"


def test_tiny_areas_have_no_gap():
    df = add_gap_score(load_clean_data())
    assert df[df["small_sample"]]["gap"].isna().all(), "Tiny areas should have no gap score"


if __name__ == "__main__":
    tests = [test_table_size, test_small_sample_count, test_rates_are_percent_not_fraction,
             test_high_stress_count, test_bc_medians, test_gap_score_top_area,
             test_tiny_areas_have_no_gap]
    failed = 0
    for t in tests:
        try:
            t()
            print("✅", t.__name__)
        except AssertionError as e:
            failed += 1
            print("❌", t.__name__, "->", e)
    print("\nAll good, safe to drive!" if failed == 0 else f"\n{failed} test(s) failed. Fix before moving on.")
