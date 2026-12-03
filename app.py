"""
app.py  -  the RentGap BC website (Streamlit dashboard).

Run it:   streamlit run app.py      (it opens in your browser)

How Streamlit works: every time someone clicks or picks something,
Streamlit re-runs this whole file from top to bottom. You don't write
"when clicked, do X". You write a normal script, and widgets just hand
you the current choice.
"""

import json

import streamlit as st
from clean_data import load_clean_data, add_gap_score, bc_medians
from charts import make_scatter, make_region_chart, make_help_bars, make_region_counts
from theme import apply_theme, masthead, ticker, kicker, gauge, footnote

st.set_page_config(page_title="RentGap BC", page_icon="🏠", layout="wide",
                   initial_sidebar_state="collapsed")


@st.cache_data   # remember the result, so the CSV isn't re-read on every click
def get_data():
    return add_gap_score(load_clean_data())


df = get_data()
bc = bc_medians(df)

# --- Look and feel (theme.py) --------------------------------------------------
with st.sidebar:
    st.markdown("### Settings")
    cursor_on = st.toggle("Custom pointer", value=True,
                          help="Turn off if the pointer feels laggy, e.g. on a projector.")
    st.markdown("---")
    st.markdown("**RentGap BC**  \nCOMP 115 Project 2 · Capilano University  \n"
                "Team: Deepak Singh, Aman, Harprabhjot Kaur, Evgeniia  \n"
                "Data: 2016 Census, BC Community Health Service Areas (Appendix A).")
apply_theme(cursor_on)

masthead("Vol. 1 · COMP 115 · Project 2", "B.C. Rental Affordability Desk",
         "Data: 2016 Census · 215 areas",
         "Is rent help in B.C. going where it's needed? An investigation of rent burden "
         "and subsidized housing across 215 community health areas.",
         "By Deepak Singh, Aman, Harprabhjot Kaur and Evgeniia · Capilano University")

hot = df[df["stress"] > 50].sort_values("help")
ticker(f"HELP vs B.C. {bc['help']:.1f}%",
       [(r["chsa"], f"{r['help']:.1f}%", f"{abs(r['help'] - bc['help']):.1f}", r["help"] < bc["help"])
        for _, r in hot.iterrows()])

kicker("The numbers")

# --- Top row: four headline numbers -----------------------------------------
in_zone = ((df["stress"] > 50) & (df["help"] < bc["help"])).sum()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Areas where most renters are stretched", int((df["stress"] > 50).sum()))
c2.metric("Typical share of renters getting help", f"{bc['help']:.1f}%")
c3.metric("Areas in the gap zone", int(in_zone))
c4.metric("Areas with too little data", int(df["small_sample"].sum()))



def read_answer(path, heading="## Step 9"):
    """Pull the written answer out of a notebook, so the website always shows the latest version."""
    try:
        notebook = json.load(open(path, encoding="utf-8"))
    except FileNotFoundError:
        return None
    for cell in notebook["cells"]:
        text = "".join(cell["source"])
        if cell["cell_type"] == "markdown" and text.startswith(heading):
            body = text.split("\n", 1)[1].strip() if "\n" in text else ""
            return None if (not body or "___" in body) else body
    return None


tab_dash, tab_hot, tab_reg, tab_help = st.tabs(["Dashboard", "Hotspots", "Regions", "Find help"])

# --- Dashboard tab: hotspot chart + area profile ------------------------------
with tab_dash:
    kicker("Market overview")
    left, right = st.columns([2, 1])
    # Fill the RIGHT column first, so the chart knows which area was picked
    with right, st.container(key="box-profile"):
        st.subheader("Area profile")
        default = sorted(df["chsa"]).index("Sunshine Coast Rural")
        name = st.selectbox("Pick an area", sorted(df["chsa"]), index=default)
        row = df[df["chsa"] == name].iloc[0]
        if row["small_sample"]:
            st.warning("Not enough data: fewer than 100 renter households.")
        else:
            st.metric("Renters paying 30%+", f"{row['stress']:.1f}%",
                      f"{row['stress'] - bc['stress']:+.1f} pts vs B.C.", delta_color="inverse")
            st.metric("Renters in subsidized housing", f"{row['help']:.1f}%",
                      f"{row['help'] - bc['help']:+.1f} pts vs B.C.")
            st.write(f"Median rent: ${row['rent']:,.0f}/month · Median income: ${row['income']:,.0f}")
            st.write(f"Gap score: {row['gap']:.0f} (positive = more need than help)")
    with left:
        st.subheader("Hotspots: stress vs help")
        st.caption("Each dot is one area. The shaded bottom-right corner is the gap zone: "
                   "most renters are stretched, but help is below the B.C. median. "
                   "The red ring is the area picked on the right.")
        with st.container(key="box-scatter"):
            st.plotly_chart(make_scatter(df, bc["help"], selected=name), theme=None)

# --- Hotspots tab (Task 1): results from task1.ipynb ---------------------------
with tab_hot:
    high = df[df["stress"] > 50].sort_values("stress", ascending=False)
    below = high[high["help"] < bc["help"]]
    reliable = df[~df["small_sample"]]
    corr = reliable["stress"].corr(reliable["help"])
    worst = high.loc[high["gap"].idxmax()]

    kicker("Investigation")
    st.header("Where renters are stretched, and where help falls short")
    st.caption("\"Stretched\" = paying 30% or more of income on rent. \"Help\" = share of renters "
               "in subsidized housing. We looked at the areas where over half of renters are stretched.")

    k1, k2, k3 = st.columns(3)
    with k1:
        st.metric("High-stress areas getting below-median help", f"{len(below)} of {len(high)}")
    with k2:
        st.metric(f"Biggest gap: {worst['chsa']}", f"{worst['help']:.1f}% helped",
                  f"{worst['help'] - bc['help']:+.1f} pts vs B.C.")
    with k3:
        st.metric("Does help follow stress?", "Barely",
                  f"correlation {corr:.2f}", delta_color="off", delta_arrow="off")

    with st.container(key="note-t1"):
        st.markdown("#### What we found")
        answer = read_answer("task1.ipynb")
        st.write(answer if answer else "The written answer in task1.ipynb isn't finished yet.")

    left, right = st.columns([3, 2])
    with left:
        st.markdown("#### Help in each high-stress area")
        st.caption("Red bars sit below the B.C. median (dashed line).")
        with st.container(key="box-bars"):
            st.plotly_chart(make_help_bars(high, bc["help"]), theme=None)
    with right:
        st.markdown(f"#### The {len(below)} areas falling short")
        for idx, r in below.sort_values("gap", ascending=False).iterrows():
            gap_txt = "not scored" if r["gap"] != r["gap"] else f"{r['gap']:.0f}"
            with st.container(key=f"card-short-{idx}"):
                st.markdown(f"**{r['chsa']}** · {r['pha']}")
                st.markdown(f"{r['stress']:.1f}% stretched · {r['help']:.1f}% helped "
                            f"(B.C. {bc['help']:.1f}%) · gap score {gap_txt}")
        st.markdown("#### Which regions they're in")
        with st.container(key="box-counts"):
            st.plotly_chart(make_region_counts(high), theme=None)

    st.markdown(f"#### All {len(high)} high-stress areas")
    table = high[["chsa", "pha", "stress", "help", "rent", "income", "gap"]].copy()
    table["below"] = table["help"] < bc["help"]
    st.dataframe(
        table, hide_index=True,
        column_config={
            "chsa": "Area", "pha": "Health region",
            "stress": st.column_config.ProgressColumn("% stretched", min_value=0, max_value=100, format="%.1f%%"),
            "help": st.column_config.ProgressColumn("% helped", min_value=0, max_value=100, format="%.1f%%"),
            "rent": st.column_config.NumberColumn("Median rent", format="$%d"),
            "income": st.column_config.NumberColumn("Median income", format="$%d"),
            "gap": st.column_config.NumberColumn("Gap score", format="%.0f"),
            "below": st.column_config.CheckboxColumn("Below-median help"),
        },
    )
    st.download_button("Download this table (CSV)", table.to_csv(index=False),
                       "high_stress_areas.csv", "text/csv")

    with st.expander("How we worked this out"):
        st.markdown(
            f"- **High-stress area:** more than 50% of renters pay 30%+ of income on rent.\n"
            f"- **Below-median help:** subsidized share under the B.C. median of {bc['help']:.1f}%.\n"
            "- **Gap score:** need rank (stress + low income) minus help rank. Higher = more need than help.\n"
            "- **Correlation** uses only areas with 100+ renter households.\n"
            "- 2016 area-level figures: they show where to look first, not who individually qualifies."
        )

# --- Regions tab (Task 2): results from task2.ipynb -----------------------------
with tab_reg:
    reliable = df[~df["small_sample"]]
    by_region = (reliable.groupby("pha")
                 .agg(areas=("chsa", "count"), stress=("stress", "median"), help=("help", "median"))
                 .reset_index())

    kicker("Regional breakdown")
    st.header("Does help differ across B.C.'s health regions?")
    st.caption("Each dot is one area. The box covers the middle half of areas in that region; "
               "the line inside it is the region's median.")

    with st.container(key="note-t2"):
        st.markdown("#### What we found")
        answer = read_answer("task2.ipynb", "## Step 6")
        st.write(answer if answer else "The written answer in task2.ipynb isn't finished yet.")

    top = by_region.loc[by_region["help"].idxmax()]
    low = by_region.loc[by_region["help"].idxmin()]
    r1, r2, r3 = st.columns(3)
    with r1:
        st.metric("Most help (median)", top["pha"], f"{top['help']:.1f}% helped", delta_color="off", delta_arrow="off")
    with r2:
        st.metric("Least help (median)", low["pha"], f"{low['help']:.1f}% helped", delta_color="off", delta_arrow="off")
    with r3:
        st.metric("Areas compared", int(by_region["areas"].sum()), "100+ renter households", delta_color="off", delta_arrow="off")

    with st.container(key="box-regions"):
        st.plotly_chart(make_region_chart(df), theme=None)

    st.markdown("#### Region summary")
    st.dataframe(
        by_region, hide_index=True,
        column_config={
            "pha": "Health region", "areas": "Areas",
            "stress": st.column_config.ProgressColumn("Median % stretched", min_value=0, max_value=100, format="%.1f%%"),
            "help": st.column_config.ProgressColumn("Median % helped", min_value=0, max_value=100, format="%.1f%%"),
        },
    )

# --- Find help tab: personal affordability check ------------------------------
with tab_help:
    kicker("Affordability check")
    st.header("Is your rent over the 30% line?")
    st.caption("Housing is called affordable when it costs less than 30% of income. "
               "Put in your own numbers. Nothing is saved.")
    a, b = st.columns(2)
    rent = a.number_input("Monthly rent ($)", min_value=0, value=1100, step=50)
    income = b.number_input("Monthly income before tax ($)", min_value=1, value=2800, step=100)
    share = rent / income * 100
    affordable = income * 0.30
    gauge(share)
    m1, m2, m3 = st.columns(3)
    m1.metric("Share of income on rent", f"{share:.0f}%",
              f"{share - 30:+.0f} pts vs 30% line", delta_color="inverse")
    m2.metric("Rent at the 30% line", f"${affordable:,.0f}")
    diff = rent - affordable
    m3.metric("Over (+) / under (−) the line", f"{'+' if diff >= 0 else '−'}${abs(diff):,.0f}/mo")
    with st.container(key="note-help"):
        if share >= 30:
            st.write("That's over the 30% line. BC Housing runs rent help programs "
                     "(RAP for working families, SAFER for renters 60+). "
                     "Check bchousing.org for current rules.")
        else:
            st.write("You're under the 30% line. If that changes, BC Housing runs rent help programs "
                     "(RAP for working families, SAFER for renters 60+). Check bchousing.org.")

footnote("Notes on the data: 2016 Census of Population, BC Community Health Service Areas. "
         "Income is for all residents, not just renters. Areas under 100 renter households "
         "are not scored. COMP 115 Project 2, Capilano University.")
