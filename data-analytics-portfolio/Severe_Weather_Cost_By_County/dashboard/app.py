
from pathlib import Path
import json

import pandas as pd
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Severe Weather Cost by County",
    page_icon="🌪️",
    layout="wide"
)

st.title("The Cost of Severe Weather by County")
st.caption("United States | 2000–2025")


# --------------------------------------------------
# 2. FILE PATHS
# --------------------------------------------------

DASHBOARD_FOLDER = Path(__file__).resolve().parent
DATA_FOLDER = DASHBOARD_FOLDER / "data"

BOUNDARY_FILE = DATA_FOLDER / "contiguous_counties_simplified.geojson"

MAP_DATA_FILE = DATA_FOLDER / "county_event_type_2000_2025.csv"

ANNUAL_DATA_FILE = (
    DATA_FOLDER / "weather_population_by_event_type_2000_2025.csv"
)


# --------------------------------------------------
# 3. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_dashboard_data():

    # Load county boundaries
    with open(BOUNDARY_FILE, "r", encoding="utf-8") as file:
        county_geojson = json.load(file)

    # Load cumulative county-event-type data
    map_data = pd.read_csv(
        MAP_DATA_FILE,
        dtype={"COUNTY_FIPS": str}
    )

    # Load annual trend data
    annual_data = pd.read_csv(
        ANNUAL_DATA_FILE,
        dtype={"COUNTY_FIPS": str}
    )

    return county_geojson, map_data, annual_data


# --------------------------------------------------
# 4. CHECK FILE AVAILABILITY
# --------------------------------------------------

required_files = [
    BOUNDARY_FILE,
    MAP_DATA_FILE,
    ANNUAL_DATA_FILE
]

missing_files = [
    file.name for file in required_files if not file.exists()
]

if missing_files:
    st.error("The following dashboard files are missing:")

    for filename in missing_files:
        st.write(f"- {filename}")

    st.stop()


# --------------------------------------------------
# 5. LOAD THE DATASETS
# --------------------------------------------------

try:
    county_geojson, map_data, annual_data = load_dashboard_data()

except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# --------------------------------------------------
# 6. VALIDATE THE DATASETS
# --------------------------------------------------

required_map_columns = [
    "COUNTY_FIPS",
    "COUNTY_NAME",
    "STATE",
    "EVENT_TYPE",
    "TOTAL_EVENTS",
    "TOTAL_DEATHS",
    "TOTAL_DAMAGE_USD",
    "CUMULATIVE_DAMAGE_PER_PERSON",
    "CUMULATIVE_DEATHS_PER_100K",
    "CUMULATIVE_EVENTS_PER_100K"
]

required_annual_columns = [
    "COUNTY_FIPS",
    "YEAR",
    "EVENT_TYPE",
    "EVENT_COUNT",
    "TOTAL_DEATHS",
    "TOTAL_DAMAGE_USD",
    "POPULATION",
    "DAMAGE_PER_PERSON",
    "DEATHS_PER_100K",
    "EVENTS_PER_100K"
]

missing_map_columns = [
    col for col in required_map_columns if col not in map_data.columns
]

missing_annual_columns = [
    col for col in required_annual_columns if col not in annual_data.columns
]

if missing_map_columns or missing_annual_columns:
    st.error("One or more required columns are missing.")

    if missing_map_columns:
        st.write("Missing map columns:", missing_map_columns)

    if missing_annual_columns:
        st.write("Missing annual columns:", missing_annual_columns)

    st.stop()


# --------------------------------------------------
# 7. DISPLAY DATA VALIDATION
# --------------------------------------------------

st.success("All dashboard datasets loaded successfully.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("County polygons", len(county_geojson["features"]))

with col2:
    st.metric("County-event-type records", f"{len(map_data):,}")

with col3:
    st.metric("Annual records", f"{len(annual_data):,}")


st.subheader("Dataset overview")

overview = pd.DataFrame({
    "Dataset": [
        "County boundaries",
        "Cumulative map data",
        "Annual trend data"
    ],
    "Records": [
        len(county_geojson["features"]),
        len(map_data),
        len(annual_data)
    ]
})

st.dataframe(overview, hide_index=True, use_container_width=True)
#******************************************************************

#*****************************************************************

# --------------------------------------------------
# 8. DISPLAY AVAILABLE FILTER VALUES
# --------------------------------------------------

st.subheader("Available analysis options")

col1, col2 = st.columns(2)

with col1:
    st.write("**Event types:**")
    st.write(map_data["EVENT_TYPE"].nunique())

with col2:
    st.write("**Study period:**")
    st.write(
        f"{annual_data['YEAR'].min()}–{annual_data['YEAR'].max()}"
    )


# --------------------------------------------------
# 9. INTERACTIVE FILTERS
# --------------------------------------------------

import plotly.express as px

st.divider()
st.header("Explore Severe Weather Impacts")

# Metric selector
metric_options = {
    "Damage per person (USD)": "CUMULATIVE_DAMAGE_PER_PERSON",
    "Deaths per 100,000 person-years": "CUMULATIVE_DEATHS_PER_100K",
    "Events per 100,000 person-years": "CUMULATIVE_EVENTS_PER_100K"
}

col1, col2 = st.columns(2)

with col1:
    selected_metric_label = st.selectbox(
        "Select impact metric",
        options=list(metric_options.keys())
    )

with col2:
    event_types = sorted(map_data["EVENT_TYPE"].dropna().unique())

    default_event = (
        event_types.index("Flash Flood")
        if "Flash Flood" in event_types
        else 0
    )

    selected_event_type = st.selectbox(
        "Select severe weather event type",
        options=event_types,
        index=default_event
    )


# --------------------------------------------------
# 10. PREPARE SELECTED MAP DATA
# --------------------------------------------------

selected_metric = metric_options[selected_metric_label]

selected_event_data = map_data[
    map_data["EVENT_TYPE"] == selected_event_type
].copy()

# Get all county GEOIDs from the GeoJSON
boundary_ids = [
    feature["properties"]["GEOID"]
    for feature in county_geojson["features"]
]

# Start with every displayed county, then attach event data
map_frame = pd.DataFrame({
    "GEOID": boundary_ids
})

map_frame = map_frame.merge(
    selected_event_data,
    left_on="GEOID",
    right_on="COUNTY_FIPS",
    how="left",
    validate="one_to_one"
)

# Determine colour scale using the 95th percentile
metric_values = map_frame[selected_metric].dropna()

if metric_values.empty:
    st.warning(
        "No recorded values are available for this event type and metric."
    )
    st.stop()

upper_limit = metric_values.quantile(0.95)

if upper_limit <= 0:
    upper_limit = metric_values.max()

if upper_limit <= 0:
    upper_limit = 1

# --------------------------------------------------
# 10A. DISPLAY IMPACT SUMMARY KPIs
# --------------------------------------------------

st.divider()
st.subheader("Severe Weather Impact Summary")

# Calculate totals for the selected event type
total_events = selected_event_data["TOTAL_EVENTS"].sum()

total_deaths = selected_event_data["TOTAL_DEATHS"].sum()

total_damage = selected_event_data["TOTAL_DAMAGE_USD"].sum(
    min_count=1
)

# Identify the county with the highest selected impact rate
highest_county_data = (
    selected_event_data[
        selected_event_data[selected_metric].notna()
    ]
    .sort_values(selected_metric, ascending=False)
)

if not highest_county_data.empty:
    highest_county = highest_county_data.iloc[0]

    highest_county_name = (
        f"{highest_county['COUNTY_NAME']}, "
        f"{highest_county['STATE']}"
    )

    highest_county_value = highest_county[selected_metric]
else:
    highest_county_name = "No available data"
    highest_county_value = None


# Display the selected impact total
if selected_metric == "CUMULATIVE_DAMAGE_PER_PERSON":
    impact_label = "Total recorded damage"
    impact_value = (
        f"${total_damage:,.2f}"
        if pd.notna(total_damage)
        else "Unavailable"
    )

elif selected_metric == "CUMULATIVE_DEATHS_PER_100K":
    impact_label = "Total recorded deaths"
    impact_value = f"{total_deaths:,.0f}"

else:
    impact_label = "Total recorded events"
    impact_value = f"{total_events:,.0f}"


# Display KPI cards
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label=impact_label,
        value=impact_value
    )

with col2:
    if highest_county_value is not None:
        st.metric(
            label="Highest-impact county",
            value=highest_county_name,
            delta=f"{highest_county_value:,.4f}"
        )
    else:
        st.metric(
            label="Highest-impact county",
            value="No available data"
        )

# --------------------------------------------------
# 11. BUILD INTERACTIVE COUNTY MAP
# --------------------------------------------------

st.subheader(
    f"{selected_event_type}: {selected_metric_label}"
)


fig = px.choropleth_map(
    map_frame,
    geojson=county_geojson,
    locations="GEOID",
    featureidkey="properties.GEOID",
    color=selected_metric,
    color_continuous_scale="OrRd",
    range_color=(0, upper_limit),
    map_style="carto-positron",
    zoom=3.2,
    center={"lat": 38.0, "lon": -97.0},
    opacity=0.75,
    hover_name="COUNTY_NAME",
    hover_data={
        "STATE": True,
        "TOTAL_EVENTS": True,
        "TOTAL_DEATHS": True,
        "TOTAL_DAMAGE_USD": ":,.0f",
        "COMPLETE_DAMAGE_EVENTS": True,
        "INCOMPLETE_DAMAGE_EVENTS": True,
        selected_metric: ":,.2f",
        "GEOID": False
    },
    labels={
        selected_metric: selected_metric_label,
        "TOTAL_EVENTS": "Total events",
        "TOTAL_DEATHS": "Total deaths",
        "TOTAL_DAMAGE_USD": "Recorded damage (USD)",
        "COMPLETE_DAMAGE_EVENTS": "Complete damage records",
        "INCOMPLETE_DAMAGE_EVENTS": "Incomplete damage records",
        "COUNTY_NAME": "County",
        "STATE": "State"
    }
)


fig.update_layout(
    height=650,
    margin={"r": 0, "t": 35, "l": 0, "b": 0},
    coloraxis_colorbar={
        "title": selected_metric_label
    }
)

map_selection = st.plotly_chart(
    fig,
    use_container_width=True,
    key="county_map",
    on_select="rerun",
    selection_mode="points"
)

# --------------------------------------------------
# 12. TEST COUNTY SELECTION
# --------------------------------------------------

st.subheader("County Selection Test")

selected_county_fips = None

selected_points = map_selection.selection.points

if selected_points:

    selected_point = selected_points[-1]

    # Retrieve county FIPS from the selected map point
    selected_county_fips = selected_point.get("location")

    # Fallback: use the selected point index
    if selected_county_fips is None:

        point_index = selected_point.get("point_index")

        if point_index is not None:
            selected_county_fips = map_frame.iloc[
                int(point_index)
            ]["GEOID"]

# Display selected county information
if selected_county_fips is not None:

    selected_county_fips = str(selected_county_fips).zfill(5)

    # Look up county information using all event types
    selected_county_info = map_data[
        map_data["COUNTY_FIPS"] == selected_county_fips
    ]

    if not selected_county_info.empty:

        county_name = selected_county_info.iloc[0]["COUNTY_NAME"]
        state_name = selected_county_info.iloc[0]["STATE"]

        st.success(
            f"Selected county: {county_name}, {state_name}"
        )

    else:
        st.warning("County information could not be retrieved.")

else:
    st.info("Select a county on the map to view its annual trends.")

# --------------------------------------------------
# 13. ANNUAL TREND CHART FOR SELECTED COUNTY
# --------------------------------------------------

st.divider()

st.subheader("Annual Severe Weather Trends")

# Match the selected map metric to its annual equivalent
annual_metric_options = {
    "CUMULATIVE_DAMAGE_PER_PERSON": {
        "column": "DAMAGE_PER_PERSON",
        "label": "Annual damage per person (USD)",
        "title": "Annual Damage per Person"
    },

    "CUMULATIVE_DEATHS_PER_100K": {
        "column": "DEATHS_PER_100K",
        "label": "Annual deaths per 100,000 people",
        "title": "Annual Death Rate"
    },

    "CUMULATIVE_EVENTS_PER_100K": {
        "column": "EVENTS_PER_100K",
        "label": "Annual events per 100,000 people",
        "title": "Annual Severe Weather Event Rate"
    }
}

annual_metric_info = annual_metric_options[selected_metric]

annual_metric = annual_metric_info["column"]

# Only display the chart when a county has been selected
if selected_county_fips is not None:

    # Filter annual data for the selected county and event type
    annual_county_data = annual_data[
        (annual_data["COUNTY_FIPS"] == selected_county_fips) &
        (annual_data["EVENT_TYPE"] == selected_event_type)
    ].copy()

    # Sort observations chronologically
    annual_county_data = annual_county_data.sort_values("YEAR")

    if not annual_county_data.empty:

        # Create a complete year range to preserve gaps
        all_years = pd.DataFrame({
            "YEAR": range(2000, 2026)
        })

        trend_data = all_years.merge(
            annual_county_data,
            on="YEAR",
            how="left"
        )

        # Build annual trend chart
        trend_fig = px.line(
            trend_data,
            x="YEAR",
            y=annual_metric,
            markers=True,
            title=(
                f"{annual_metric_info['title']}: "
                f"{county_name}, {state_name}"
            ),
            labels={
                "YEAR": "Year",
                annual_metric: annual_metric_info["label"]
            },
            hover_data={
                "EVENT_COUNT": True,
                "TOTAL_DEATHS": True,
                "POPULATION": ":,.0f"
            }
        )

        trend_fig.update_traces(
            connectgaps=False,
            line={"width": 2}
        )

        trend_fig.update_layout(
            height=450,
            hovermode="x unified",
            xaxis={
                "title": "Year",
                "dtick": 2
            },
            yaxis={
                "title": annual_metric_info["label"]
            },
            margin={
                "r": 20,
                "t": 60,
                "l": 20,
                "b": 20
            }
        )

        st.plotly_chart(
            trend_fig,
            use_container_width=True
        )

        st.caption(
            "The chart shows annual values for the selected county "
            "and event type. Missing years are left as gaps rather "
            "than being assumed to have zero impact."
        )

    else:

        st.warning(
            f"No annual records were found for this county "
            f"and event type: {selected_event_type}."
        )

else:

    st.info(
        "Click a county on the map to display its annual trend."
    )


# --------------------------------------------------
# 14. EVENT-TYPE COMPARISON FOR SELECTED COUNTY
# --------------------------------------------------

st.divider()

st.subheader("Severe Weather Impact by Event Type")

# Only display the comparison when a county is selected
if selected_county_fips is not None:

    # Retrieve all event types for the selected county
    county_event_comparison = annual_data[
        annual_data["COUNTY_FIPS"] == selected_county_fips
    ].copy()

    if not county_event_comparison.empty:

        # Aggregate annual values across the study period
        event_comparison = (
            county_event_comparison
            .groupby("EVENT_TYPE", as_index=False)
            .agg({
                "DAMAGE_PER_PERSON": lambda x: x.sum(min_count=1),
                "DEATHS_PER_100K": "sum",
                "EVENTS_PER_100K": "sum"
            })
        )

        # Select the metric corresponding to the map
        comparison_metric = annual_metric_info["column"]

        # Remove unavailable values, but retain recorded zeros
        event_comparison = event_comparison[
            event_comparison[comparison_metric].notna()
        ].copy()

        if not event_comparison.empty:

            # Sort event types from highest to lowest impact
            event_comparison = event_comparison.sort_values(
                comparison_metric,
                ascending=True
            )

            # Create horizontal comparison chart
            comparison_fig = px.bar(
                event_comparison,
                x=comparison_metric,
                y="EVENT_TYPE",
                orientation="h",
                title=(
                    f"{annual_metric_info['title']} "
                    f"by Weather Event Type: "
                    f"{county_name}, {state_name}"
                ),
                labels={
                    comparison_metric: annual_metric_info["label"],
                    "EVENT_TYPE": "Weather event type"
                },
                hover_data={
                    comparison_metric: ":,.4f"
                }
            )

            comparison_fig.update_layout(
                height=650,
                xaxis_title=annual_metric_info["label"],
                yaxis_title="Weather event type",
                margin={
                    "r": 20,
                    "t": 60,
                    "l": 20,
                    "b": 20
                }
            )

            st.plotly_chart(
                comparison_fig,
                use_container_width=True
            )

            st.caption(
                "The chart compares cumulative annual impact rates "
                "across weather event types for the selected county "
                "during 2000–2025. Missing damage values are excluded "
                "rather than treated as zero."
            )

        else:

            st.warning(
                "No available values were found for this county "
                "and impact metric."
            )

    else:

        st.warning(
            "No event-type records were found for the selected county."
        )

else:

    st.info(
        "Select a county on the map to compare its severe weather "
        "impacts across event types."
    )

#=====================================================================
# Display selected filter information
st.caption(
    f"Event type: {selected_event_type} | "
    f"Metric: {selected_metric_label} | "
    "Study period: 2000–2025"
)

# Explain missing values
st.info(
    "Counties without a recorded value for the selected event type "
    "may have no recorded events or no available complete damage data. "
    "Missing damage values are not treated as zero."
)


