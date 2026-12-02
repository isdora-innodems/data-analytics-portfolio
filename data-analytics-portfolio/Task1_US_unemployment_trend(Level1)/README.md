# 🇺🇸 US Unemployment Rate Analysis and Interactive Dashboard

An end-to-end data analytics project exploring historical unemployment trends across the United States using Python, Pandas, Plotly and Streamlit.

**[🚀 Explore the Live Dashboard](https://us-unemployment-dashboard.streamlit.app/)**

---

## 📌 Project Overview

This project analyses historical monthly unemployment data across the United States from January 1976 to October 2026.

The analysis explores long-term national unemployment patterns, compares unemployment rates across the 50 US states, and examines geographical differences in unemployment.

An interactive dashboard was developed using Python and Streamlit, allowing users to explore historical trends, select states, investigate changes over different reporting periods, and compare state-level unemployment against the national rate.

The project demonstrates an end-to-end data analytics workflow, from data exploration and cleaning to analysis, visualisation and interactive dashboard deployment.

## 🎯 Project Objectives

The main objectives were to:

- Analyse historical US national unemployment trends.
- Compare unemployment rates across the 50 US states.
- Identify states with the highest and lowest unemployment rates.
- Explore changes in unemployment over selected periods.
- Examine geographical differences in unemployment.
- Develop an interactive dashboard to communicate analytical findings.

## 🛠️ Tools and Technologies

| Tool | Application |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data cleaning, manipulation and analysis |
| Plotly Express | Interactive data visualisations |
| Streamlit | Interactive dashboard development |
| Jupyter Notebook | Data exploration and preparation |
| Git and GitHub | Version control and project hosting |
| Streamlit Community Cloud | Dashboard deployment |
| Visual Studio Code | Development environment |

## 📊 Dataset

The project uses historical monthly US unemployment data obtained from [ChartWidgets – US Unemployment Rate](https://chartwidgets.com/charts/unemployment-rate.html).

The dataset is attributed to Federal Reserve Economic Data (FRED), maintained by the Federal Reserve Bank of St. Louis, with the US Bureau of Labor Statistics (BLS) as the original data provider.

**Dataset details:**

- **Frequency:** Monthly
- **Time coverage:** January 1976 – October 2026
- **Geographical coverage:** 50 US states, the District of Columbia and Puerto Rico, alongside the US national unemployment rate.
- **Unit of measurement:** Percentage (%)

The final state-level analysis focuses on the 50 US states, excluding the District of Columbia and Puerto Rico.

## 🧹 Data Cleaning and Preparation

The data preparation process involved:

1. Converted the `date` column to datetime format.
2. Created a working copy of the original dataset for cleaning.
3. Dropped the October 2025 observation because unemployment values were missing across all 50 states, the District of Columbia and the US national series. Puerto Rico was the only geography with a reported value.
4. Applied linear interpolation to fill Puerto Rico's missing observations for March and April 2020, preserving these historically important COVID-19 reporting periods.
5. Checked column names and data types for consistency.
6. Checked the cleaned dataset for remaining missing values and duplicate records.
7. Saved the cleaned dataset in long and wide formats.
8. Excluded the District of Columbia and Puerto Rico from the final state-level analysis.

**Final state-level dataset:**

- 50 US states
- 609 monthly reporting periods
- 30,450 observations

## 🔍 Exploratory Data Analysis

The exploratory analysis examined national unemployment trends and differences across states.

Key analytical activities included:

- Analysing national unemployment trends over time.
- Calculating descriptive statistics.
- Examining changes in annual unemployment averages.
- Identifying unusually high unemployment observations.
- Comparing state unemployment rates.
- Examining geographical patterns through visualisations.

## 💡 Key Findings

### National Unemployment Trends

- The national unemployment rate reached a historical peak of **14.8% in April 2020**, during the COVID-19 economic disruption.
- Unemployment also increased significantly during the early 1980s recession and the 2007–2009 Great Recession.
- The national unemployment rate subsequently declined during economic recovery periods.

### State-Level Unemployment Patterns

Based on October 2026 data:

**Five states with the highest unemployment rates**

| State | Unemployment Rate |
|---|---:|
| Connecticut | 5.1% |
| California | 5.0% |
| Michigan | 5.0% |
| Arizona | 4.9% |
| Oregon | 4.9% |

**Five states with the lowest unemployment rates**

| State | Unemployment Rate |
|---|---:|
| South Dakota | 2.0% |
| North Dakota | 2.2% |
| New Hampshire | 2.5% |
| Vermont | 2.6% |
| Hawaii | 2.8% |
| Nebraska | 2.8% |

Hawaii and Nebraska shared the fifth-lowest position, both recording 2.8%.

## 📈 Interactive Dashboard

**[Open the Live US Unemployment Dashboard](https://us-unemployment-dashboard.streamlit.app/)**

The dashboard provides an interactive way to explore the unemployment data through the following features:

- **KPI indicators:** Summarise unemployment performance and provide comparisons against the national rate.
- **Date-range selection:** Explore unemployment trends across different reporting periods.
- **State selection:** Select states for comparison with the national unemployment rate.
- **National trend visualisation:** Explore historical US unemployment patterns.
- **State comparison visualisation:** Examine state-level unemployment trends alongside the national rate.
- **US choropleth map:** Explore geographical differences across the 50 states.
- **State rankings:** Identify the five states with the highest and lowest unemployment rates.

## 📁 Project Structure

```text
Task1_US_unemployment_trend(Level1)/
│
├── dashboard/
│   ├── dashboard.py
│   └── requirements.txt
│
├── data/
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

## ⚙️ Installation and Usage

To run the project locally:

### 1. Clone the repository

```bash
git clone https://github.com/isdora-innodems/data-analytics-portfolio.git
```

### 2. Navigate to the project directory

```bash
cd data-analytics-portfolio/data-analytics-portfolio/Task1_US_unemployment_trend(Level1)
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit dashboard

```bash
streamlit run dashboard/dashboard.py
```

The dashboard will launch in your web browser.

**Note:** The original raw dataset is not included in the public repository. The processed datasets used by the dashboard are included.

## ✅ Quality Assurance

The dashboard was tested to verify:

- Correct operation of date-range and state-selection filters.
- Accuracy of unemployment indicators.
- Correct calculation of unemployment rate differences.
- Accuracy of the highest and lowest state rankings.
- Consistency of state-level records.
- Absence of duplicate state records and missing unemployment rates in the October 2026 reporting month.

All completed dashboard checks passed.

## 🎓 Skills Demonstrated

This project demonstrates practical experience in:

- Data cleaning and preprocessing.
- Exploratory data analysis (EDA).
- Descriptive statistical analysis.
- Time-series data analysis.
- Data visualisation and storytelling.
- Interactive dashboard development.
- Python programming and data manipulation.
- GitHub version control.
- Cloud deployment using Streamlit Community Cloud.

## 📝 Conclusion

This project demonstrates how raw data can be transformed into meaningful insights through a structured data analytics workflow.

By combining historical analysis, statistical summaries and interactive visualisations, the dashboard provides an accessible way to investigate US unemployment trends and compare labour-market conditions across individual states.

The project also demonstrates the practical application of Python-based analytics in developing and deploying interactive tools for communicating data-driven findings.

---

**Developed as part of the Zarnite Data Analyst Internship portfolio.**