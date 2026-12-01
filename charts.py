"""
charts.py  -  shared interactive charts (Plotly).

These functions read the clean table and draw the charts. The website
(app.py) and the notebooks use the same functions, so the charts always match.
"""

import plotly.express as px
import plotly.graph_objects as go

LABELS = {
    "stress": "% of renters paying 30%+ of income",
    "help": "% of renters in subsidized housing",
    "pha": "Health region",
    "rent": "Median rent ($/month)",
    "income": "Median income ($/year)",
    "gap": "Gap score",
}

# One clearly different colour per region (colour-blind friendly palette)
REGION_COLORS = {
    "Fraser": "#0072B2",             # blue
    "Interior": "#E69F00",           # orange
    "Northern": "#009E73",           # green
    "Vancouver Coastal": "#CC79A7",  # pink
    "Vancouver Island": "#F0E442",   # yellow
}
REGION_ORDER = list(REGION_COLORS)

ZONE_RED = "#E3120B"   # editorial red (same red as the website theme)
INK = "#111111"


def _style(fig):
    """Shared look: white chart, black axes, red guide lines that follow the pointer."""
    fig.update_layout(
        font=dict(family="Space Grotesk, sans-serif", color=INK, size=13),
        paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF",
        hoverlabel=dict(bgcolor=INK, bordercolor=INK,
                        font=dict(color="#FFE14D", family="JetBrains Mono, monospace")),
    )
    axis = dict(showline=True, linecolor=INK, linewidth=2, ticks="outside", tickcolor=INK,
                showgrid=True, gridcolor="#EFE6D2", zeroline=False,
                showspikes=True, spikemode="across", spikecolor=ZONE_RED,
                spikethickness=1, spikedash="solid", spikesnap="cursor",
                automargin=True)   # make room for long area names
    fig.update_xaxes(**axis)
    fig.update_yaxes(**axis)
    fig.update_traces(marker_line_color=INK, marker_line_width=1.5, selector=dict(type="bar"))
    return fig


def make_scatter(df, bc_help, selected=None):
    """Hotspot chart (Task 1): every reliable area, stress across, help up.

    selected = the name of the area picked on the website; it gets a red ring.
    """
    reliable = df[~df["small_sample"]]
    fig = px.scatter(
        reliable, x="stress", y="help", color="pha", hover_name="chsa",
        hover_data={"rent": True, "income": True, "gap": True},
        labels=LABELS, color_discrete_map=REGION_COLORS,
        category_orders={"pha": REGION_ORDER},
    )

    # 1. Shade the gap zone: the bottom-right corner (over 50% stress, below-median help)
    x_max = reliable["stress"].max() + 3
    fig.add_shape(type="rect", x0=50, x1=x_max, y0=-2, y1=bc_help,
                  fillcolor="rgba(227, 18, 11, 0.10)", line_width=0, layer="below")
    fig.add_annotation(x=x_max, y=-1.5, text="<b>Gap zone</b>: high stress, low help",
                       showarrow=False, xanchor="right", yanchor="bottom",
                       font=dict(color=ZONE_RED))

    # 2. Label the two dashed lines so nobody has to guess what they mean
    fig.add_vline(x=50, line_dash="dash", line_color=ZONE_RED, line_width=2,
                  annotation_text="50%: most renters stretched",
                  annotation_position="top left", annotation_font_color=ZONE_RED)
    fig.add_hline(y=bc_help, line_dash="dash", line_color=ZONE_RED, line_width=2,
                  annotation_text=f"B.C. median help: {bc_help:.1f}%",
                  annotation_position="top left", annotation_font_color=ZONE_RED)

    # 3. Put a red ring around the area picked in the Area profile
    if selected is not None:
        row = reliable[reliable["chsa"] == selected]
        if not row.empty:
            fig.add_trace(go.Scatter(
                x=row["stress"], y=row["help"], mode="markers+text",
                text=[selected], textposition="middle right",
                textfont=dict(color=ZONE_RED, size=14),
                marker=dict(size=20, color="rgba(0,0,0,0)", line=dict(color=ZONE_RED, width=3)),
                hoverinfo="skip", showlegend=False,
            ))

    fig.update_layout(legend_title_text="Health region",
                      xaxis_range=[reliable["stress"].min() - 3, x_max + 12])  # room for the ring's label
    fig.update_traces(marker=dict(line=dict(color=INK, width=1)),
                      selector=dict(type="scatter", mode="markers"))
    return _style(fig)


def make_region_chart(df):
    """Region chart (Task 2): every area as a dot, one box per health region."""
    reliable = df[~df["small_sample"]]
    fig = px.box(reliable, x="pha", y="help", points="all", hover_name="chsa",
                 color="pha", color_discrete_map=REGION_COLORS,
                 category_orders={"pha": REGION_ORDER}, labels=LABELS)
    fig.update_layout(showlegend=False)
    return _style(fig)


def make_help_bars(high, bc_help):
    """Chart A (Task 1): subsidy rate in each high-stress area, against the B.C. median."""
    data = high.sort_values("help").copy()
    data["status"] = ["Below B.C. median" if v < bc_help else "At or above median" for v in data["help"]]
    fig = px.bar(
        data, x="help", y="chsa", orientation="h", color="status",
        color_discrete_map={"Below B.C. median": ZONE_RED, "At or above median": "#9C9486"},
        hover_data={"stress": True, "income": True, "rent": True, "status": False},
        labels={**LABELS, "chsa": "", "status": ""},
    )
    fig.add_vline(x=bc_help, line_dash="dash", line_color=ZONE_RED, line_width=2,
                  annotation_text=f"B.C. median help: {bc_help:.1f}%",
                  annotation_position="top", annotation_font_color=ZONE_RED)
    fig.update_layout(height=600, yaxis={"categoryorder": "total ascending"})
    return _style(fig)


# make_tiles(df) - the tile map - is a stretch goal. We build it with Claude
# only after the notebook and the basic website both work.


def make_region_counts(high):
    """How many high-stress areas sit in each health region."""
    counts = high["pha"].value_counts().reindex(REGION_ORDER, fill_value=0).reset_index()
    counts.columns = ["pha", "areas"]
    fig = px.bar(counts, x="areas", y="pha", orientation="h", color="pha",
                 color_discrete_map=REGION_COLORS, labels={"pha": "", "areas": "High-stress areas"})
    fig.update_layout(showlegend=False, height=260, margin=dict(l=0, r=0, t=10, b=0),
                      yaxis=dict(categoryorder="array", categoryarray=REGION_ORDER[::-1]))
    return _style(fig)
