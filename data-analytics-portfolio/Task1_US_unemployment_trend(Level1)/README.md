# US Unemployment Rate Analysis and Dashboard

## 1. Project Overview

This project analyses historical monthly unemployment data across the United States from January 1976 to October 2026.

The project focuses on understanding national unemployment patterns, comparing unemployment rates across individual states, and identifying geographical differences in unemployment.

An interactive dashboard was developed using Python and Streamlit to allow users to explore unemployment trends over different reporting periods and compare individual states against the national unemployment rate.

## 2. Project Objectives

The main objectives are to:

- Analyse historical US national unemployment trends.
- Compare unemployment rates across the 50 US states.
- Identify states with the highest and lowest unemployment rates.
- Explore changes in unemployment over selected periods.
- Develop an interactive dashboard for presenting analytical findings.

## 3. Tools and Technologies

- **Python:** Data analysis and processing.
- **Pandas:** Data cleaning, manipulation and analysis.
- **Plotly Express:** Interactive data visualisations.
- **Streamlit:** Interactive dashboard development.
- **Jupyter Notebook:** Exploratory data analysis and data preparation.
- **Visual Studio Code:** Development environment.

## 4. Dataset

The project uses historical monthly US unemployment data downloaded from [ChartWidgets – US Unemployment Rate](https://chartwidgets.com/charts/unemployment-rate.html).

The dataset is attributed to Federal Reserve Economic Data (FRED), maintained by the Federal Reserve Bank of St. Louis, with the U.S. Bureau of Labor Statistics (BLS) as the original data provider.

- **Original file:** `unemployment-states.csv`
- **Frequency:** Monthly
- **Time coverage:** January 1976 – October 2026
- **Geographical coverage:** 50 US states, the District of Columbia, and Puerto Rico, alongside the US national unemployment rate.
- **Unit of measurement:** Percentage (%)

The final state-level analysis focuses on the 50 US states, excluding the District of Columbia and Puerto Rico.

## 5. Data Cleaning and Preparation

The data preparation process included:

- Converted the `date` column to datetime format.
- Created a working copy of the original dataset (`df_clean`) for cleaning.
- Dropped the October 2025 observation because unemployment values were missing across all 50 states, the District of Columbia, and the US national series. Puerto Rico was the only geography with a reported value.
- Applied linear interpolation to fill Puerto Rico's missing unemployment observations for March and April 2020, preserving these historically important COVID-19 reporting periods.
- Checked column names and data types for consistency. No additional column-name standardisation was required.
- Checked the cleaned dataset for remaining missing values and duplicate records.
- Saved the cleaned dataset as `unemployment_clean_long.csv`.
- Excluded the District of Columbia and Puerto Rico from the final state-level analysis to focus on the 50 US states.

The final state-level dataset contains **30,450 observations**, representing 50 states across 609 monthly reporting periods.

## 6. Exploratory Data Analysis

The analysis examined national unemployment trends and differences across states.

Key analytical activities included:

- Analysing national unemployment trends over time.
- Calculating descriptive statistics.
- Examining changes in annual unemployment averages.
- Identifying unusually high unemployment observations.
- Comparing state unemployment rates.
- Examining geographical patterns using visualisations.

## 7. Key Findings

### National Unemployment Trends

- The national unemployment rate reached a historical peak of **14.8% in April 2020** during the COVID-19 economic disruption.
- Unemployment also increased significantly during the early 1980s recession and the 2007–2009 Great Recession.
- The national unemployment rate subsequently declined during economic recovery periods.

### State-Level Unemployment Patterns

Based on October 2026 data:

**Five highest unemployment rates**

| State | Unemployment Rate |
|---|---:|
| Connecticut | 5.1% |
| California | 5.0% |
| Michigan | 5.0% |
| Arizona | 4.9% |
| Oregon | 4.9% |

**Five lowest unemployment rates**

| State | Unemployment Rate |
|---|---:|
| South Dakota | 2.0% |
| North Dakota | 2.2% |
| New Hampshire | 2.5% |
| Vermont | 2.6% |
| Hawaii | 2.8% |
| Nebraska | 2.8% |

Hawaii and Nebraska were tied at 2.8%, sharing the fifth-lowest position.

## 8. Interactive Dashboard

The Streamlit dashboard provides the following features:

- **KPI indicators:** Displays the national unemployment rate, selected state unemployment rate, difference from the national rate, and latest reporting month.
- **Date-range filter:** Allows users to explore different reporting periods.
- **State selection:** Allows users to select an individual state for comparison against the national rate.
- **National trend chart:** Displays historical national unemployment trends.
- **State comparison chart:** Compares national and selected state unemployment rates over time.
- **US choropleth map:** Displays unemployment rate differences across the 50 states.
- **State rankings:** Highlights the five states with the highest and lowest unemployment rates.

## 9. Project Structure

```text
Task1_US_unemployment_trend(Level1)/
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   ├── raw/
│   │   └── unemployment-states.csv
│   │
│   └── processed/
│       ├── unemployment_clean_long.csv
│       ├── unemployment_clean_wide.csv
│       └── US_unemployment_clean.csv
│
├── notebooks/
│   ├── 01_Data_exploration.ipynb
│   ├── 02_Data_cleaning_transformation.ipynb
│   └── 03_EDA.ipynb
│
├── docs/
│   └── About_data.txt
│
├── README.md
└── requirements.txt
```

## 10. Installation and Usage

### Prerequisites

- Python installed on your computer.
- Basic familiarity with the command line.

### 1. Download the project

Download or clone the project files and navigate to the project directory.

### 2. Install the required libraries

Run:

```bash
pip install -r requirements.txt
```

### 3. Run the dashboard

From the main project directory, execute:

```bash
streamlit run dashboard/dashboard.py
```

Streamlit will launch the dashboard in your web browser.

## 11. Quality Assurance

The dashboard was tested to verify:

- Correct operation of date-range and state-selection filters.
- Accuracy of national and state unemployment indicators.
- Correct calculation of unemployment rate differences.
- Accuracy of the highest and lowest state rankings.
- Consistency of state-level records.
- Absence of duplicate state records and missing unemployment rates in the October 2026 reporting month.

All completed dashboard checks passed.

## 12. Conclusion

This project demonstrates the use of Python for data cleaning, exploratory data analysis, statistical summaries and interactive data visualisation.

The dashboard provides an accessible way to explore historical US unemployment trends and compare unemployment rates across individual states.

It also demonstrates how analytical findings can be transformed into an interactive tool for communicating insights effectively.