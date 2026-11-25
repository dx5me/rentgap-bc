"""
charts.py  -  THE GAUGES on our dashboard.

Car analogy: a car has gauges (speed, fuel, temperature) that read from the
engine. These functions read from the clean table and draw interactive
charts. The website (app.py) and the notebook both use the same gauges,
so the charts always match.
"""

import plotly.express as px

LABELS = {
    "stress": "% of renters paying 30%+ of income",
    "help": "% of renters in subsidized housing",
    "pha": "Health region",
    "rent": "Median rent ($/month)",
    "income": "Median income ($/year)",
    "gap": "Gap score",
}


def make_scatter(df, bc_help):
    """Hotspot chart (Task 1): every reliable area, stress across, help up."""
    reliable = df[~df["small_sample"]]
    fig = px.scatter(
        reliable, x="stress", y="help", color="pha", hover_name="chsa",
        hover_data={"rent": True, "income": True, "gap": True},
        labels=LABELS,
    )
    # Dashed lines mark the "gap zone": over 50% stress AND below-median help
    fig.add_vline(x=50, line_dash="dash", line_color="orangered")
    fig.add_hline(y=bc_help, line_dash="dash", line_color="orangered")
    return fig


def make_region_chart(df):
    """Region chart (Task 2): every area as a dot, one box per health region."""
    reliable = df[~df["small_sample"]]
    fig = px.box(reliable, x="pha", y="help", points="all", hover_name="chsa", labels=LABELS)
    return fig


# make_tiles(df) - the tile map - is a stretch goal. We build it with Claude
# only after the notebook and the basic website both work.
