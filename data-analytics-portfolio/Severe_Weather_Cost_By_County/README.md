# The Cost of Severe Weather by County (2000–2025)

An interactive data analytics project exploring the economic and human impacts of severe weather across United States counties.

**Project:** Zarnite Data Analyst Internship – Level 3  
**Tools:** Python, Pandas, NumPy, GeoPandas, Plotly, Streamlit, Jupyter Notebook  
**Study period:** 2000–2025

[View the Live Dashboard](https://data-analytics-portfolio-pgedp4kcapxjsonhhm7kc6.streamlit.app/) · [GitHub Repository](https://github.com/isdora-innodems/data-analytics-portfolio/tree/main/data-analytics-portfolio/Severe_Weather_Cost_By_County)

---

## 1. Project Overview

Severe weather events can cause substantial economic damage, loss of life, and disruption to communities. However, the impacts are not distributed equally across geographical areas.

This project analyses historical severe weather events across United States counties between 2000 and 2025. It combines NOAA Storm Events records with county-level population estimates and geographical boundary data to investigate how weather-related impacts vary by county, event type, and year.

The project focuses on three main measures:

- **Economic impact:** Recorded storm damage per person.
- **Human impact:** Weather-related deaths per 100,000 people.
- **Event frequency:** Recorded severe weather events per 100,000 people.

An interactive Streamlit dashboard allows users to explore geographical patterns, compare weather event types, and examine historical trends for individual counties.

## 2. Project Objectives

The main objectives were to:

1. Identify counties experiencing high recorded economic losses from severe weather.
2. Compare weather-related damage across counties after accounting for population size.
3. Investigate which severe weather event types contribute most to recorded damage and fatalities.
4. Examine geographical patterns in severe weather event frequency.
5. Analyse how economic and human impacts have changed over time.
6. Develop an interactive county-level dashboard connecting geographical, annual, and event-type analysis.

## 3. Data Sources

The analysis uses three primary data sources.

| Source | Purpose |
|---|---|
| [NOAA Storm Events Database](https://www.ncdc.noaa.gov/stormevents/) | Historical storm events, event types, property damage, crop damage, and deaths. |
| [US Census Bureau](https://www.census.gov/data/datasets/time-series/demo/popest/2020s-counties-total.html) | Annual county population estimates. |
| [Census TIGER/Line](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html) | County geographical boundaries used for spatial analysis. |

The study period covers 2000–2025.

## 4. Tools and Technologies

| Technology | Application |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning, transformation, and aggregation |
| NumPy | Numerical calculations |
| GeoPandas | Geographical data processing |
| Plotly | Interactive maps and charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Exploratory analysis and documentation |
| VS Code | Development environment |
| Git and GitHub | Version control and portfolio management |

## 5. Methodology

The project followed a structured data analytics workflow.

### 5.1 Data collection and inspection

Historical NOAA Storm Events records were collected for the 2000–2025 study period. County population estimates and geographical boundary data were obtained from the US Census Bureau.

The datasets were inspected for missing values, duplicate records, inconsistent identifiers, and geographical coverage.

### 5.2 Data cleaning

The cleaning process included:

- Standardising county identifiers using five-digit county FIPS codes.
- Converting NOAA property and crop damage values into numerical USD amounts.
- Handling damage suffixes such as K, M, and B.
- Combining property and crop damage where complete information was available.
- Combining direct and indirect deaths.
- Investigating missing and unusual damage values.
- Checking duplicate event records and county identifiers.

Missing damage values were preserved as missing rather than automatically interpreted as zero.

### 5.3 Data integration

NOAA storm records were matched with Census population estimates using county FIPS identifiers and the relevant year.

The integrated data was aggregated to the county-year-event-type level before being used for population-adjusted calculations.

County geographical boundaries were subsequently used to support the spatial analysis.

### 5.4 Metric calculations

The project developed three principal population-adjusted measures.

**Damage per person**

\[
\text{Damage per Person} =
\frac{\text{Total Recorded Damage}}{\text{County Population}}
\]

**Deaths per 100,000 people**

\[
\text{Death Rate} =
\frac{\text{Total Deaths}}{\text{County Population}}
\times 100,000
\]

**Events per 100,000 people**

\[
\text{Event Rate} =
\frac{\text{Recorded Event Count}}{\text{County Population}}
\times 100,000
\]

Annual measures were calculated using the corresponding county-year population estimates.

For cumulative county comparisons, annual population-adjusted rates were aggregated across the study period. These cumulative rates represent sums of annual rates, not averages.

## 6. Key Findings

The final population-matched analytical dataset contains:

| Measure | Result |
|---|---:|
| Recorded storm events | 934,845 |
| Recorded deaths | 6,420 |
| Recorded damage with complete damage values | Approximately $172.22 billion |
| County coverage in analytical data | 3,107 |
| Severe weather event categories | 27 |
| Study period | 2000–2025 |

### 6.1 Economic damage

The analysis recorded approximately $172.22 billion in damage across events with complete damage information.

The event-type analysis identified the following categories as the largest contributors to recorded damage:

| Event type | Recorded damage |
|---|---:|
| Flash Flood | Approximately $74.21 billion |
| Flood | Approximately $34.46 billion |
| Tornado | Approximately $32.09 billion |
| Hail | Approximately $19.84 billion |
| Thunderstorm Wind | Approximately $8.17 billion |

These figures represent recorded damage, not necessarily the full economic cost of all severe weather events.

### 6.2 Weather-related deaths

The analysis recorded 6,420 weather-related deaths.

The leading event categories by recorded deaths included:

- Tornado: 1,922 deaths.
- Flash Flood: 1,762 deaths.
- Lightning: 806 deaths.
- Thunderstorm Wind: 805 deaths.
- Flood: 590 deaths.

### 6.3 Historical patterns

The exploratory analysis identified notable variation in recorded impacts over time.

- 2011 recorded a substantial increase in deaths, with 789 deaths.
- 2017 recorded a major damage peak of approximately $46.61 billion.

These patterns should be interpreted alongside changes in NOAA reporting completeness and the limitations of nominal damage values.

## 7. Interactive Dashboard

The project includes a Streamlit dashboard that allows users to explore county-level severe weather impacts.

### Dashboard features

**1. Impact metric selection**

Users can switch between:

- Damage per person (USD).
- Deaths per 100,000 person-years.
- Events per 100,000 person-years.

**2. Event-type filtering**

Users can select individual severe weather categories to examine their geographical and historical impacts.

**3. Interactive county map**

The county-level choropleth map displays the selected event type and impact metric. Selecting a county provides access to its corresponding analysis.

**4. Impact summary indicators**

The dashboard displays the recorded total for the selected event category and the county with the highest value for the selected population-adjusted metric.

**5. Annual trend analysis**

Selecting a county displays its annual impact trend for the selected event type and metric.

**6. Event-type comparison**

The comparison chart displays cumulative annual impact rates across weather event types for the selected county.

The annual trend and event-type comparison charts respond to the selected county and impact metric.

## 8. Quality Assurance

The project underwent data and dashboard validation.

The checks included:

- Duplicate record checks.
- County FIPS validation.
- County boundary matching.
- Damage conversion and calculation checks.
- Population integration checks.
- Validation of deaths and event-rate calculations.
- Reconciliation of aggregate totals.
- Dashboard metric-switching tests.
- County selection and chart interaction tests.
- Missing-value handling tests.

The dashboard interaction tests confirmed that the map, summary indicators, annual trend chart, and event-type comparison respond correctly to the available selections.

Missing damage values remain gaps rather than being treated as zero.

## 9. Data Limitations

The findings should be interpreted in light of several limitations.

**Incomplete damage reporting:** NOAA damage information is not complete for every recorded event. Damage totals therefore represent records with available damage values rather than the full cost of all events.

**Changes in reporting completeness:** Damage reporting completeness varies across the study period, making direct comparisons between some years less reliable.

**Nominal dollar values:** Recorded damage values have not been adjusted for inflation. A dollar recorded in an earlier year is not directly equivalent in purchasing power to a dollar recorded in a later year.

**Population estimates:** Census population estimates and their vintages vary across the study period.

**Geographical coverage:** The analytical dataset covers 3,107 counties, while the displayed simplified county map contains 3,099 contiguous-US county polygons. Consequently, not every analytical county appears on the displayed map.

**Unmatched records:** Some county-coded NOAA records could not be resolved to the validated county geography or matched population data and were excluded from the population-matched analysis.

**Population-adjusted rates:** Smaller counties can have relatively high per-person or per-100,000 rates even when their absolute number of events, deaths, or damage is comparatively low.

These limitations are important when interpreting county rankings and historical comparisons.

## 10. Project Structure

The repository is organised into analytical notebooks, dashboard files, and supporting datasets.

```text
Severe_Weather_Cost_By_County/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── final/
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_data_integration.ipynb
│   ├── 04_eda.ipynb
│   └── 05_visualisation.ipynb
│
├── dashboard/
│   ├── app.py
│   ├── requirements.txt
│   └── data/
|
│
├── README.md
└── requirements.txt
```

*Note: Update this illustrative structure to match the final repository contents before publishing.*

## 11. Running the Dashboard Locally

### Prerequisites

- Python 3.12 or a compatible Python version.
- Git.
- VS Code or another Python development environment.

### Installation

Clone the repository:

```bash
git clone https://github.com/isdora-innodems/data-analytics-portfolio
```

Move into the project directory:

```bash
cd Severe_Weather_Cost_By_County
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit dashboard:

```bash
streamlit run dashboard/app.py
```

Ensure that the dashboard data files are available in the expected `dashboard/data/` directory.

## 12. Conclusion

This project demonstrates how multiple public datasets can be integrated to investigate the economic and human impacts of severe weather at county level.

By combining storm event records, population estimates, and geographical boundaries, the analysis provides a more meaningful basis for comparing counties with different population sizes.

The interactive dashboard makes these findings accessible through geographical exploration, annual trends, and event-type comparisons.

The project demonstrates practical skills in data acquisition, data cleaning, data integration, exploratory data analysis, population-adjusted metric development, geospatial analysis, interactive visualisation, dashboard development, and quality assurance.

---

**Project developed as part of the Zarnite Data Analyst Internship.**