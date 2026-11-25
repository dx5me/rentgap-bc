"""
app.py  -  THE CAR'S BODY AND DASHBOARD: the website people actually see.

Run it:   streamlit run app.py      (it opens in your browser)

How Streamlit thinks (important!): every time someone clicks or picks
something, Streamlit re-runs this whole file from top to bottom. Like a
car's screen refreshing: you never write "when clicked, do X". You write a
normal script, and widgets just hand you the current choice.

NOTE: not yet tested by Claude (Streamlit wasn't available in its workspace).
Your first run IS the test. If it errors, paste the full error to Claude.
"""

import streamlit as st
from clean_data import load_clean_data, add_gap_score, bc_medians
from charts import make_scatter, make_region_chart

st.set_page_config(page_title="RentGap BC", layout="wide")


@st.cache_data   # remember the result, so the CSV isn't re-read on every click
def get_data():
    return add_gap_score(load_clean_data())


df = get_data()
bc = bc_medians(df)

st.title("RentGap BC")
st.write("Is rent help in B.C. going where it's needed? 2016 Census, 215 areas.")

# --- Top row: four headline numbers -----------------------------------------
in_zone = ((df["stress"] > 50) & (df["help"] < bc["help"])).sum()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Areas where most renters are stretched", int((df["stress"] > 50).sum()))
c2.metric("Typical share of renters getting help", f"{bc['help']:.1f}%")
c3.metric("Areas in the gap zone", int(in_zone))
c4.metric("Areas with too little data", int(df["small_sample"].sum()))

tab_dash, tab_reg, tab_help = st.tabs(["Dashboard", "Regions", "Find help"])

# --- Dashboard tab: hotspot chart + area profile ------------------------------
with tab_dash:
    left, right = st.columns([2, 1])
    # Fill the RIGHT column first, so the chart knows which area was picked
    with right:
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
        st.plotly_chart(make_scatter(df, bc["help"], selected=name))

# --- Regions tab ---------------------------------------------------------------
with tab_reg:
    st.info("Finding: [P3 writes the Task 2 answer here]")
    st.plotly_chart(make_region_chart(df))

# --- Find help tab (simple version) --------------------------------------------
with tab_help:
    st.subheader("Is your rent over the 30% line?")
    rent = st.number_input("Monthly rent ($)", min_value=0, value=1100, step=50)
    income = st.number_input("Monthly income ($)", min_value=1, value=2800, step=100)
    share = rent / income * 100
    st.metric("Share of income on rent", f"{share:.0f}%")
    if share >= 30:
        st.write("That's over the 30% line. BC Housing runs rent help programs "
                 "(RAP for families, SAFER for renters 60+). Check bchousing.org for current rules.")

st.caption("Data: 2016 Census of Population, BC Community Health Service Areas. "
           "Income is for all residents, not just renters. Areas under 100 renter households are not scored.")
