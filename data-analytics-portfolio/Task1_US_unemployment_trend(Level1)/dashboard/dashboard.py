import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Configure dashboard
st.set_page_config(
    page_title="US Unemployment Dashboard",
    layout="wide"
)

st.title("🇺🇸 US Unemployment Rate Dashboard")

st.markdown("""
This interactive dashboard explores unemployment trends across the
United States from 1976 to 2026.

It provides an overview of national unemployment patterns, allows
comparisons between individual states and the national rate, and
highlights geographical differences in unemployment across the
50 US states.

Use the filters in the sidebar to explore different reporting
periods and compare individual states.
""")
# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the CSV file
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "unemployment_clean_long.csv"

# Load data
if not DATA_PATH.exists():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

# Load processed dataset and normalize the date column for the dashboard
df = pd.read_csv(DATA_PATH, parse_dates=["Date"]).rename(columns={"Date": "date"})

# Exclude non-state geographical entries
excluded_areas = ["District of Columbia", "Puerto Rico"]

df = df[~df["State"].isin(excluded_areas)].copy()

# Validate geographical coverage
total_states = df["State"].nunique()

st.sidebar.subheader("Dataset Information")
st.sidebar.write(f"Number of US states: {total_states}")

if total_states != 50:
    st.warning(f"Expected 50 states but found {total_states}.")
else:
    st.sidebar.success("All 50 US states included.")

#########################################################
# Get the earliest and latest dates in the dataset
min_date = df["date"].min().date()
max_date = df["date"].max().date()

# Add date range selector to sidebar
st.sidebar.subheader("Select Date Range")

date_range = st.sidebar.date_input(
    "Choose reporting period:",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Filter dataset based on selected dates
if len(date_range) == 2:

    start_date, end_date = date_range

    df = df[
        (df["date"].dt.date >= start_date) &
        (df["date"].dt.date <= end_date)
    ].copy()

# Check whether the selected period contains data
if df.empty:
    st.warning("No unemployment data available for the selected date range.")
    st.stop()

###########################################################
# Identify the latest reporting date in the selected period
latest_date = df["date"].max()

# Get all state records for the latest reporting date
latest_df = df[df["date"] == latest_date].copy()

# Get available states
states = sorted(df["State"].unique())

st.sidebar.subheader("Dashboard Filters")

# State selection
default_state = "California" if "California" in states else states[0]

selected_state = st.sidebar.selectbox(
    "Select a State to Compare:",
    states,
    index=states.index(default_state)
)

# Filter and sort data for the selected state
filtered_df = (
    df[df["State"] == selected_state]
    .sort_values("date")
    .copy()
)

# Get the selected state's latest observation
selected_latest_rows = latest_df[
    latest_df["State"] == selected_state
]

if selected_latest_rows.empty:
    st.warning("No data available for the selected state in the latest reporting month.")
    st.stop()

selected_latest = selected_latest_rows.iloc[0]

# Extract unemployment rates
national_rate = selected_latest["US_National_Rate"]
state_rate = selected_latest["Unemployment_Rate"]

# Calculate difference from national rate
rate_difference = state_rate - national_rate

# Get first and latest observations within the selected date range
first_observation = filtered_df.iloc[0]
last_observation = filtered_df.iloc[-1]

# Calculate overall unemployment rate change
state_change = (
    last_observation["Unemployment_Rate"]
    - first_observation["Unemployment_Rate"]
)

# Display KPI section
st.subheader("📊 Unemployment Overview")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        label="US National Unemployment",
        value=f"{national_rate:.2f}%"
    )

with kpi2:
    st.metric(
        label=f"{selected_state} Unemployment",
        value=f"{state_rate:.2f}%"
    )

with kpi3:
    st.metric(
        label="Difference from National",
        value=f"{rate_difference:+.2f} pp",
        help="Difference measured in percentage points"
    )

with kpi4:
    st.metric(
        label="Latest Reporting Month",
        value=selected_latest["date"].strftime("%b %Y")
    )

st.divider()

st.subheader("📉 Unemployment Change Analysis")

st.metric(
    label=f"{selected_state} Overall Change",
    value=f"{state_change:+.2f} pp",
    delta_color="inverse",
    help="Difference between the first and last unemployment rates in the selected date range."
)

# Prepare national unemployment data
national_df = (
    df[["date", "US_National_Rate"]]
    .drop_duplicates()
    .sort_values("date")
    .reset_index(drop=True)
)

# National unemployment trend
st.subheader("🇺🇸 US National Unemployment Trend")

fig_national = px.line(
    national_df,
    x="date",
    y="US_National_Rate",
    title="Monthly US National Unemployment Rate",
    labels={
        "date": "Date",
        "US_National_Rate": "Unemployment Rate (%)"
    }
)

fig_national.update_traces(
    line=dict(width=2)
)

fig_national.update_layout(
    hovermode="x unified",
    height=400,

    title=dict(
        x=0.02,
        xanchor="left"
    ),

    yaxis_title="Unemployment Rate (%)",
    xaxis_title="Year",

    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    ),

    font=dict(size=12)
)

st.plotly_chart(fig_national, width="stretch")

st.divider()

st.subheader("📈 Unemployment Trends and Geographic Distribution")

col1, col2 = st.columns(2)

with col1:
    # 1. Line Chart: National Rate vs. Selected State
    fig_line = px.line(
        filtered_df,
        x='date',
        y=['US_National_Rate', 'Unemployment_Rate'],
        labels={'value': 'Unemployment Rate (%)', 'date': 'Date', 'variable': 'Series'},
        title=f"National Rate vs. {selected_state} Over Time"
    )
    # Rename legend items cleanly
    newnames = {'US_National_Rate': 'US National Rate', 'Unemployment_Rate': f'{selected_state}'}
    fig_line.for_each_trace(lambda t: t.update(name=newnames[t.name]))

    fig_line.update_layout(
        hovermode="x unified",
        height=400,

        title=dict(
            x=0.02,
            xanchor="left"
        ),

        xaxis_title="Year",
        yaxis_title="Unemployment Rate (%)",

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        font=dict(size=12)
    )

    st.plotly_chart(fig_line, width="stretch")

with col2:
    # Map of the 50 US states
    fig_map = px.choropleth(
        latest_df,
        locations="State_Code",
        locationmode="USA-states",
        color="Unemployment_Rate",
        scope="usa",
        color_continuous_scale="Reds",
        hover_name="State",
        hover_data={
            "State_Code": False,
            "Unemployment_Rate": ":.2f"
        },
        labels={
            "Unemployment_Rate": "Unemployment Rate (%)"
        },
        title=f"State Unemployment Rates ({latest_date.strftime('%B %Y')})"
    )

    fig_map.update_layout(
        height=400,

        title=dict(
            x=0.02,
            xanchor="left"
        ),

        margin=dict(
            l=10,
            r=10,
            t=60,
            b=10
        ),

        font=dict(size=12),

        coloraxis_colorbar=dict(
            title="Unemployment<br>Rate (%)"
        )
    )

    st.plotly_chart(fig_map, width="stretch")


# State rankings section - full page width
st.divider()
st.subheader("🏆 State Unemployment Rankings")

# Identify the five highest unemployment rates
top_5 = latest_df.nlargest(
    5,
    "Unemployment_Rate"
)

# Identify the five lowest unemployment rates
bottom_5 = latest_df.nsmallest(
    5,
    "Unemployment_Rate"
)

# Create two columns
rank_col1, rank_col2 = st.columns(2)

# Highest unemployment rates
with rank_col1:

    fig_highest = px.bar(
        top_5.sort_values("Unemployment_Rate"),
        x="Unemployment_Rate",
        y="State",
        orientation="h",
        title="Five Highest Unemployment Rates",
        labels={
            "Unemployment_Rate": "Unemployment Rate (%)",
            "State": "State"
        },
        text_auto=".2f"
    )

    fig_highest.update_layout(
        height=350,
        title=dict(x=0.02, xanchor="left"),
        xaxis_title="Unemployment Rate (%)",
        yaxis_title="",
        margin=dict(l=20, r=20, t=60, b=20),
        font=dict(size=12)
    )

    fig_highest.update_traces(
        textposition="outside"
    )

    st.plotly_chart(fig_highest, width="stretch")


# Lowest unemployment rates
with rank_col2:

    fig_lowest = px.bar(
        bottom_5.sort_values("Unemployment_Rate", ascending=False),
        x="Unemployment_Rate",
        y="State",
        orientation="h",
        title="Five Lowest Unemployment Rates",
        labels={
            "Unemployment_Rate": "Unemployment Rate (%)",
            "State": "State"
        },
        text_auto=".2f"
    )

    fig_lowest.update_layout(
        height=350,
        title=dict(x=0.02, xanchor="left"),
        xaxis_title="Unemployment Rate (%)",
        yaxis_title="",
        margin=dict(l=20, r=20, t=60, b=20),
        font=dict(size=12)
    )

    fig_lowest.update_traces(
        textposition="outside"
    )

    st.plotly_chart(fig_lowest, width="stretch")

st.caption(
    "Rankings are based on the latest available reporting month "
    "within the selected date range."
)

st.divider()

st.caption(
    "US Unemployment Rate Dashboard | Data Analysis Portfolio Project | 2026"
)
