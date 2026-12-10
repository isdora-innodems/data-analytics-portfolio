# NYC 311 Service Requests: A Borough-Level and Spatiotemporal Analysis

## Project Overview

This project analyses New York City's 311 service requests recorded during the 2025 calendar year. The analysis explores the most frequently reported complaint categories across the five boroughs, the geographical distribution of service requests, and patterns in request submissions by weekday and hour.

The project uses Python for data cleaning, exploratory data analysis, and visualisation. It aims to demonstrate how public service request data can be transformed into meaningful insights about urban service demand and reporting patterns.

## Project Objectives

1. Identify the most frequently reported complaint categories across New York City's five boroughs.
2. Examine the geographical distribution of service requests using latitude and longitude.
3. Investigate temporal patterns in request submissions by weekday and hour.
4. Communicate the findings through clear visualisations and an interactive geographical map.

## Dataset

**Source:** NYC Open Data

**Dataset:** [311 Service Requests from 2020 to Present](https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9)

**Dataset ID:** `erm2-nwe9`

**Analysis period:** 1 January 2025 – 31 December 2025

**Download date:** 8 December 2026

The original downloaded dataset contained 3,655,760 records. After filtering for requests created during 2025, the analysis dataset contained **3,655,759 records**.

## Tools and Technologies

- **Python:** Primary programming language.
- **Pandas:** Data cleaning, transformation, and analysis.
- **NumPy:** Numerical operations.
- **Matplotlib and Seaborn:** Statistical visualisations.
- **Plotly:** Interactive geographical mapping.
- **Jupyter Notebook:** Exploratory analysis and documentation.
- **Git and GitHub:** Version control and project hosting.

## Methodology

The project followed these main stages:

### 1. Data Understanding
- Examined the dataset structure, columns, data types, and date coverage.
- Assessed missing values and category distributions.
- Investigated the representation of the five boroughs.

### 2. Data Cleaning
- Filtered records to the 2025 calendar year.
- Converted date fields into datetime format.
- Checked for duplicate request identifiers and duplicate records.
- Standardised five complaint-category capitalization variants, reducing the distinct category labels from 198 to 193.
- Assessed missing values without introducing unsupported replacements.
- Flagged records marked Closed without a closing date and records with closing dates preceding creation dates.

### 3. Exploratory Data Analysis
- Examined overall complaint-category frequencies.
- Compared the leading complaint categories across the five boroughs.
- Explored the geographical distribution of requests.
- Investigated weekday and hourly submission patterns.

### 4. Visualisation
- Created a borough-level complaint-category heatmap.
- Developed an interactive geographical point map using Plotly.
- Created a weekday-hour heatmap to examine temporal patterns.

## Key Findings

### 1. Complaint Categories

Illegal Parking was the most frequently reported complaint category, with **577,257 requests**, followed by:

- Noise - Residential: 463,349
- HEAT/HOT WATER: 315,948
- Noise - Street/Sidewalk: 173,049
- Blocked Driveway: 172,723

Complaint patterns differed across boroughs:

- **Bronx:** Noise - Residential accounted for 25.02% of borough requests.
- **Brooklyn:** Illegal Parking was the leading category, representing 21.19%.
- **Manhattan:** HEAT/HOT WATER was the leading category, representing 10.58%.
- **Queens:** Illegal Parking represented 20.74%.
- **Staten Island:** Illegal Parking was the leading category, representing 12.99%.

Noise - Residential appeared among the five leading complaint categories in all five boroughs.

### 2. Geographical Distribution

Of the 3,655,759 requests, 3,605,599 (approximately 98.63%) contained geographical coordinates.

An interactive point map was created using a reproducible random sample of 50,000 geographically identifiable requests.

The map illustrates the geographical distribution of sampled requests across the five boroughs.

### 3. Temporal Patterns

The weekday-hour analysis revealed several patterns:

- Monday recorded the highest number of requests, with 547,378.
- Sunday recorded the lowest, with 483,895.
- 10:00 was the busiest hour overall, with 217,825 requests.
- The highest individual weekday-hour combination was Monday at 10:00, with 35,264 requests.
- The lowest was Tuesday at 04:00, with 5,535 requests.

Request submissions were generally concentrated during weekday morning and midday hours, while weekends showed relatively greater evening activity.

These findings describe request submission times, not necessarily when the reported incidents occurred.

## Project Visualisations

### Complaint Categories by Borough

![Complaint Categories by Borough](images/complaint_categories_by_borough_heatmap.png)

### Geographical Distribution

[Open the Interactive NYC 311 Point Map](https://isdora-innodems.github.io/data-analytics-portfolio/data-analytics-portfolio/NYC_311_Complaint_Analysis/images/nyc_311_point_map_2025.html)

### Weekday and Hourly Patterns

![Weekday-Hour Heatmap](images/weekday_hour_heatmap.png)

## Repository Structure


```
NYC_311_Complaint_Analysis/
│
├── .gitignore
├── LICENCE
├── README.md
├── requirements.txt
│
├── data/
│   ├── raw/
│   │   └── 311_Service_Requests_from_2020_to_Present_20261208(2).csv
│   └── processed/
│       └── nyc_311_cleaned_2025.csv
│
├── notebooks/
│   ├── 02_Data_understanding.ipynb
│   ├── 03_data_cleaning.ipynb
│   └── 04_exploratory_data_analysis.ipynb
│
├── images/
│   ├── complaint_categories_by_borough_heatmap.png
│   ├── monthly_request_trend.png
│   ├── monthly_requests_by_borough.png
│   ├── nyc_311_point_map_2025.html
│   ├── requests_by_agency.png
│   ├── requests_by_borough.png
│   ├── requests_by_hour.png
│   ├── requests_by_status.png
│   ├── requests_by_weekday.png
│   ├── top_15_complaint_categories.png
│   └── weekday_hour_heatmap.png
│
└── reports/
    ├── EDA_Report.md
    ├── NYC_311_Data_Cleaning_Report.md
    ├── data_profiling_report.md
    ├── data_quality_assessment.md
    ├── nyc_311_analysis_report.md
    └── project_proposal.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project directory

```bash
cd NYC_311_Complaint_Analysis
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Obtain the dataset

Download the dataset from [NYC Open Data](https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9).

Place the downloaded CSV in the project's `data/raw/` directory. Use the notebooks to follow the data understanding, cleaning, and exploratory analysis stages.

**Note:** The notebooks may require the CSV filename and file path to match the values specified in their code.

## Limitations

- Service request counts reflect reporting behaviour and do not necessarily represent the actual frequency of underlying incidents.
- Borough comparisons are not adjusted for population size or land area.
- Approximately 1.37% of records lacked geographical coordinates.
- The geographical map uses a sample of 50,000 records rather than all geographically identifiable records.
- Some records contained missing or inconsistent closing dates.
- Creation timestamps indicate when requests were submitted, not necessarily when incidents occurred.

## Detailed Analysis

For the full methodology, data-quality assessment, borough-level comparisons, and interpretation of results, see:

[Read the Full Analysis Report](reports/nyc_311_analysis_report.md)

## Author

**Developed as part of the Zarnite Data Analyst Internship Project**

This project demonstrates practical skills in data acquisition, data cleaning, exploratory data analysis, Python programming, and data visualisation using a real-world public dataset.