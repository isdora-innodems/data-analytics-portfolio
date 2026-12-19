
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Africa's Digital and Energy Divide",
    page_icon="🌍",
    layout="wide"
)

# =====================================================
# 2. DASHBOARD TITLE
# =====================================================

st.title("🌍 Africa's Digital and Energy Divide")

st.markdown(
    """
    Exploring electricity access, mobile connectivity and
    internet usage across 54 African countries since 2000.
    """
)

st.divider()

# =====================================================
# 3. PROJECT PATHS
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "data" / "processed"

# =====================================================
# 4. LOAD DATASETS
# =====================================================

@st.cache_data
def load_data():

    electricity = pd.read_csv(
        DATA_FOLDER / "africa_electricity_access.csv"
    )

    # Restrict electricity to the common study period
    electricity = electricity[
        electricity["Year"].between(2000, 2024)
    ].copy()

    mobile = pd.read_csv(
        DATA_FOLDER / "mobile_connectivity_clean.csv"
    )

    internet = pd.read_csv(
        DATA_FOLDER / "internet_usage_2000_2024.csv"
    )

    gdp = pd.read_csv(
        DATA_FOLDER / "gdp_per_capita_2000_2024.csv"
    )

    population = pd.read_csv(
        DATA_FOLDER / "population_2000_2024.csv"
    )

    return electricity, mobile, internet, gdp, population


try:

    (
        electricity,
        mobile,
        internet,
        gdp,
        population
    ) = load_data()

except FileNotFoundError as error:

    st.error(f"Dataset file not found: {error.filename}")

    st.stop()


# =====================================================
# 5. DASHBOARD OVERVIEW
# =====================================================

st.success("All five datasets loaded successfully!")

st.subheader("Dataset overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("African countries", "54")

with col2:
    st.metric("Indicators", "3")

with col3:
    st.metric("Study period", "2000–2024")


# =====================================================
# 6. DATASET RECORD SUMMARY
# =====================================================

st.subheader("Dataset records")

dataset_summary = pd.DataFrame({

    "Dataset": [
        "Electricity access",
        "Mobile connectivity",
        "Internet usage",
        "GDP per capita",
        "Population"
    ],

    "Records": [
        len(electricity),
        len(mobile),
        len(internet),
        len(gdp),
        len(population)
    ],

    "Countries": [
        electricity["ISO3"].nunique(),
        mobile["ISO3"].nunique(),
        internet["ISO3"].nunique(),
        gdp["ISO3"].nunique(),
        population["ISO3"].nunique()
    ],

    "Missing values": [
        electricity["Electricity_Access"].isna().sum(),
        mobile["Mobile_Subscriptions"].isna().sum(),
        internet["Internet_Usage"].isna().sum(),
        gdp["GDP_Per_Capita"].isna().sum(),
        population["Population"].isna().sum()
    ]

})

st.dataframe(
    dataset_summary,
    use_container_width=True,
    hide_index=True
)



# =====================================================
# 7. ANIMATED ELECTRICITY ACCESS CHOROPLETH
# =====================================================

st.divider()

st.header("Electricity Access Across Africa")

st.markdown(
    """
    Explore how access to electricity has changed across
    African countries between 2000 and 2024 using the
    animated map.
    """
)

# ---------------------------------------------
# 7.1 PREPARE ANIMATION DATA
# ---------------------------------------------

electricity_animation = electricity.copy()

# Ensure year is numeric
electricity_animation["Year"] = (
    electricity_animation["Year"].astype(int)
)

# Sort records by country and year
electricity_animation = electricity_animation.sort_values(
    ["Year", "ISO3"]
)

# ---------------------------------------------
# 7.2 CREATE ANIMATED CHOROPLETH
# ---------------------------------------------

fig = px.choropleth(
    electricity_animation,

    locations="ISO3",

    locationmode="ISO-3",

    color="Electricity_Access",

    animation_frame="Year",

    animation_group="ISO3",

    hover_name="Country",

    hover_data={
        "ISO3": True,
        "Region": True,
        "Year": True,
        "Electricity_Access": ":.1f"
    },

    color_continuous_scale="YlGnBu",

    range_color=(0, 100),

    labels={
        "Electricity_Access": "Electricity access (%)"
    },

    title="Electricity Access Across Africa (2000–2024)"
)

# ---------------------------------------------
# 7.3 MAP APPEARANCE
# ---------------------------------------------

fig.update_geos(
    scope="africa",
    showframe=False,
    showcoastlines=True,
    showcountries=True,
    showland=True,
    landcolor="lightgrey",
    fitbounds="locations"
)

fig.update_layout(

    template="plotly_white",

    title_x=0.5,

    height=650,

    margin={
        "l": 0,
        "r": 0,
        "t": 60,
        "b": 0
    },

    coloraxis_colorbar={
        "title": "Electricity access (%)"
    },

    # Animation speed
    updatemenus=[
        {
            "type": "buttons",
            "showactive": False,
            "x": 0.05,
            "y": -0.08,
            "xanchor": "left",
            "yanchor": "top",
            "buttons": [
                {
                    "label": "▶ Play",
                    "method": "animate",
                    "args": [
                        None,
                        {
                            "frame": {
                                "duration": 800,
                                "redraw": True
                            },
                            "transition": {
                                "duration": 300
                            },
                            "fromcurrent": True,
                            "mode": "immediate"
                        }
                    ]
                },
                {
                    "label": "❚❚ Pause",
                    "method": "animate",
                    "args": [
                        [None],
                        {
                            "frame": {
                                "duration": 0,
                                "redraw": False
                            },
                            "mode": "immediate",
                            "transition": {
                                "duration": 0
                            }
                        }
                    ]
                }
            ]
        }
    ],

    # Timeline appearance
    sliders=[
        {
            "active": 24,
            "currentvalue": {
                "prefix": "Year: ",
                "visible": True,
                "xanchor": "center"
            },
            "pad": {
                "t": 50,
                "b": 10
            },
            "len": 0.85,
            "x": 0.12,
            "y": -0.08,
            "steps": [
                {
                    "label": str(year),
                    "method": "animate",
                    "args": [
                        [str(year)],
                        {
                            "frame": {
                                "duration": 0,
                                "redraw": True
                            },
                            "mode": "immediate",
                            "transition": {
                                "duration": 0
                            }
                        }
                    ]
                }
                for year in sorted(
                    electricity_animation["Year"].unique()
                )
            ]
        }
    ]
)



# ---------------------------------------------
# 7.4 DISPLAY ANIMATED MAP WITH COUNTRY SELECTION
# ---------------------------------------------

map_event = st.plotly_chart(
    fig,
    use_container_width=True,
    key="electricity_map",
    on_select="rerun",
    selection_mode="points"
)

# Get the selected country's ISO3 code
selected_points = map_event.selection.points

selected_iso3 = None

if selected_points:
    selected_iso3 = selected_points[0].get("location")

# ---------------------------------------------
# 7.5 SELECTED COUNTRY TRENDS
# ---------------------------------------------

st.divider()

st.subheader("Selected Country Trends")

if selected_iso3:

    # Get country name
    country_info = electricity[
        electricity["ISO3"] == selected_iso3
    ]

    if not country_info.empty:

        selected_country = country_info.iloc[0]["Country"]

        st.markdown(
            f"Historical trends for **{selected_country}** "
            f"({selected_iso3}), from 2000 to 2024."
        )

        # Filter the three datasets
        country_electricity = electricity[
            electricity["ISO3"] == selected_iso3
        ].sort_values("Year")

        country_mobile = mobile[
            mobile["ISO3"] == selected_iso3
        ].sort_values("Year")

        country_internet = internet[
            internet["ISO3"] == selected_iso3
        ].sort_values("Year")

        col1, col2, col3 = st.columns(3)

        # Electricity trend
        with col1:

            electricity_trend = px.line(
                country_electricity,
                x="Year",
                y="Electricity_Access",
                markers=True,
                title="Electricity Access",
                labels={
                    "Year": "Year",
                    "Electricity_Access": "Access (%)"
                }
            )

            electricity_trend.update_layout(
                template="plotly_white",
                height=400
            )

            electricity_trend.update_yaxes(range=[0, 100])

            st.plotly_chart(
                electricity_trend,
                use_container_width=True
            )

        # Mobile connectivity trend
        with col2:

            mobile_trend = px.line(
                country_mobile,
                x="Year",
                y="Mobile_Subscriptions",
                markers=True,
                title="Mobile Connectivity",
                labels={
                    "Year": "Year",
                    "Mobile_Subscriptions": "Subscriptions per 100 people"
                }
            )

            mobile_trend.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(
                mobile_trend,
                use_container_width=True
            )

        # Internet usage trend
        with col3:

            internet_trend = px.line(
                country_internet,
                x="Year",
                y="Internet_Usage",
                markers=True,
                title="Internet Usage",
                labels={
                    "Year": "Year",
                    "Internet_Usage": "Internet users (%)"
                }
            )

            internet_trend.update_layout(
                template="plotly_white",
                height=400
            )

            internet_trend.update_yaxes(range=[0, 100])

            st.plotly_chart(
                internet_trend,
                use_container_width=True
            )

    else:

        st.warning("Country information could not be found.")

else:

    st.info(
        "Click a country on the animated electricity map "
        "to view its electricity, mobile connectivity, "
        "and internet usage trends."
    )

st.caption(
    "Source: World Bank World Development Indicators, "
    "indicator EG.ELC.ACCS.ZS. "
    "Missing observations are not treated as zero. "
    "The colour scale is fixed at 0–100% across all years."
)



# =====================================================
# 8. SLOPE CHARTS: SELECTED COUNTRY COMPARISON
# =====================================================

import plotly.graph_objects as go
from plotly.colors import qualitative

st.divider()

st.header("Changes in Electricity and Digital Connectivity")

st.markdown(
    """
    Compare changes in electricity access, mobile connectivity,
    and internet usage across selected African countries.
    Select one or more countries below to update all three charts.
    """
)

# Get available country names
country_options = sorted(
    set(electricity["Country"].dropna())
    | set(mobile["Country"].dropna())
    | set(internet["Country"].dropna())
)

# Country selector shared by all three charts
default_countries = (
    ["Kenya"] if "Kenya" in country_options else []
)

selected_countries = st.multiselect(
    "Select countries to compare:",
    options=country_options,
    default=default_countries,
    placeholder="Choose one or more countries"
)

# Assign a consistent colour to each country
palette = qualitative.Plotly

country_colors = {
    country: palette[i % len(palette)]
    for i, country in enumerate(country_options)
}


def create_slope_chart(
    df,
    value_column,
    end_year,
    title,
    y_axis_title,
    selected_countries,
    y_axis_range=None
):

    comparison = df[
        (df["Year"].isin([2000, end_year]))
        & (df["Country"].isin(selected_countries))
    ].copy()

    comparison = comparison.pivot_table(
        index=["Country", "ISO3", "Region"],
        columns="Year",
        values=value_column
    ).dropna(
        subset=[2000, end_year]
    ).reset_index()

    fig = go.Figure()

    for _, row in comparison.iterrows():

        country = row["Country"]

        fig.add_trace(
            go.Scatter(
                x=[2000, end_year],
                y=[row[2000], row[end_year]],
                mode="lines+markers",
                name=country,
                line=dict(
                    width=3,
                    color=country_colors[country]
                ),
                marker=dict(size=9),
                hovertemplate=(
                    "<b>" + country + "</b><br>"
                    "Year: %{x}<br>"
                    "Value: %{y:.2f}<extra></extra>"
                )
            )
        )

    fig.update_layout(
        title=title,
        template="plotly_white",
        height=480,
        xaxis_title="Year",
        yaxis_title=y_axis_title,
        xaxis=dict(
            tickmode="array",
            tickvals=[2000, end_year]
        ),
        yaxis=dict(
            range=y_axis_range
        ) if y_axis_range else {},
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        ),
        margin=dict(l=40, r=20, t=90, b=40)
    )

    return fig, len(comparison)


# Display charts only when at least one country is selected
if not selected_countries:

    st.info("Please select at least one country to display the charts.")

else:

    col1, col2, col3 = st.columns(3)

    # Electricity access: 2000–2024
    with col1:

        electricity_fig, electricity_count = create_slope_chart(
            electricity,
            "Electricity_Access",
            2024,
            "Electricity Access",
            "Population with electricity access (%)",
            selected_countries,
            y_axis_range=[0, 100]
        )

        st.plotly_chart(
            electricity_fig,
            use_container_width=True
        )

        st.caption(
            f"2000–2024 | {electricity_count} countries displayed"
        )

    # Mobile connectivity: 2000–2022
    with col2:

        mobile_fig, mobile_count = create_slope_chart(
            mobile,
            "Mobile_Subscriptions",
            2022,
            "Mobile Connectivity",
            "Mobile subscriptions per 100 people",
            selected_countries
        )

        st.plotly_chart(
            mobile_fig,
            use_container_width=True
        )

        st.caption(
            f"2000–2022 | {mobile_count} countries displayed"
        )

    # Internet usage: 2000–2024
    with col3:

        internet_fig, internet_count = create_slope_chart(
            internet,
            "Internet_Usage",
            2024,
            "Internet Usage",
            "Individuals using the internet (%)",
            selected_countries,
            y_axis_range=[0, 100]
        )

        st.plotly_chart(
            internet_fig,
            use_container_width=True
        )

        st.caption(
            f"2000–2024 | {internet_count} countries displayed"
        )

# =====================================================
# 9. GDP PER CAPITA VS INTERNET USAGE (2024)
# =====================================================

import plotly.express as px

st.divider()

st.header("GDP per Capita and Internet Usage")

st.markdown(
    """
    Explore the relationship between economic development and
    internet usage across African countries in 2024.

    Each bubble represents a country. Larger bubbles indicate
    larger populations, while colours represent African regions.
    """
)

# Load GDP and population datasets
gdp = pd.read_csv(
    PROJECT_ROOT / "data" / "processed" / "gdp_per_capita_2000_2024.csv"
)

population = pd.read_csv(
    PROJECT_ROOT / "data" / "processed" / "population_2000_2024.csv"
)

# Merge internet, GDP and population data
economic_df = internet.merge(
    gdp[["ISO3", "Year", "GDP_Per_Capita"]],
    on=["ISO3", "Year"],
    how="left",
    validate="one_to_one"
).merge(
    population[["ISO3", "Year", "Population"]],
    on=["ISO3", "Year"],
    how="left",
    validate="one_to_one"
)

# Select 2024 observations
economic_2024_df = economic_df[
    economic_df["Year"] == 2024
].copy()

# Keep countries with complete data for the chart
bubble_df = economic_2024_df.dropna(
    subset=[
        "Internet_Usage",
        "GDP_Per_Capita",
        "Population",
        "Region"
    ]
).copy()

# Exclude invalid values for the logarithmic GDP axis
bubble_df = bubble_df[
    (bubble_df["GDP_Per_Capita"] > 0)
    & (bubble_df["Population"] > 0)
].copy()

# Create the bubble scatter plot
if not bubble_df.empty:

    fig = px.scatter(
        bubble_df,
        x="GDP_Per_Capita",
        y="Internet_Usage",
        size="Population",
        color="Region",
        hover_name="Country",
        hover_data={
            "GDP_Per_Capita": ":,.2f",
            "Internet_Usage": ":.2f",
            "Population": ":,.0f",
            "Region": True
        },
        log_x=True,
        size_max=45,
        title="Internet Usage vs GDP per Capita in Africa (2024)",
        labels={
            "GDP_Per_Capita": "GDP per Capita (Current US$)",
            "Internet_Usage": "Individuals Using the Internet (%)",
            "Population": "Population",
            "Region": "African Region"
        }
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=650,
        legend_title_text="African Region",
        margin=dict(l=50, r=30, t=80, b=50)
    )

    fig.update_yaxes(
        range=[0, 100]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        f"2024 | {len(bubble_df)} countries displayed "
        f"out of {len(economic_2024_df)} countries."
    )

else:

    st.warning(
        "No countries have complete data for the 2024 bubble chart."
    )



# =====================================================
# 8. DATASET PREVIEW
# =====================================================

with st.expander("View dataset previews"):

    st.write("Electricity access")
    st.dataframe(electricity.head())

    st.write("Mobile connectivity")
    st.dataframe(mobile.head())

    st.write("Internet usage")
    st.dataframe(internet.head())

    st.write("GDP per capita")
    st.dataframe(gdp.head())

    st.write("Population")
    st.dataframe(population.head())


# =====================================================
# 9. DASHBOARD FOOTER
# =====================================================

st.divider()

st.caption(
    "Zarnite Data Analyst Internship | "
    "Africa's Digital and Energy Divide"
)
