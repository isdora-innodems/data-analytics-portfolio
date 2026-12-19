# Africa's Digital and Energy Divide

## Zarnite Data Analyst Internship — Level 2–3 Project

## Live Dashboard

Explore the interactive dashboard here:

**[Launch Africa's Digital and Energy Divide Dashboard](https://africa-digital-energy-divide.streamlit.app/)**

The dashboard allows users to explore electricity access, mobile connectivity, internet usage, country-level trends, and the relationship between internet usage and GDP per capita across Africa.

### Project Overview

This project investigates how access to electricity, mobile connectivity, and the internet has changed across Africa's 54 countries since 2000. It examines differences between countries and regions, identifies leading and lagging countries, and explores the relationship between internet usage and economic development.

The project was completed as part of the **Zarnite Data Analyst Internship**.

### Research Question

**How has access to electricity, mobile phones and the internet changed across Africa's 54 countries since 2000? Which countries are leading, and which are falling behind?**

### Project Objectives

- Analyse changes in electricity access across African countries.
- Examine trends in mobile cellular subscriptions per 100 people.
- Investigate the growth of internet usage across the continent.
- Compare country-level and regional differences.
- Explore the relationship between internet usage and GDP per capita.
- Develop an interactive dashboard to communicate the findings.

### Data Sources

The primary data source is the **World Bank World Development Indicators (WDI)** database.

| Indicator | World Bank Indicator Code | Description |
|---|---|---|
| Access to electricity | `EG.ELC.ACCS.ZS` | Percentage of the population with access to electricity |
| Mobile cellular subscriptions | `IT.CEL.SETS.P2` | Mobile cellular subscriptions per 100 people |
| Individuals using the internet | `IT.NET.USER.ZS` | Percentage of the population using the internet |
| GDP per capita | `NY.GDP.PCAP.CD` | GDP per capita in current US dollars |
| Population | `SP.POP.TOTL` | Total population |

The main study period is **2000–2024**. However, the latest complete common year for mobile connectivity is 2022, so mobile comparisons use 2000–2022.

### Tools and Technologies

- **Python** – data collection, cleaning, processing and analysis.
- **Pandas and NumPy** – data manipulation and numerical analysis.
- **Requests** – retrieving data from online sources.
- **Plotly** – interactive charts and visualisations.
- **Streamlit** – interactive dashboard development.
- **Jupyter Notebook** – exploratory data analysis and documentation.

### Project Structure

```text
africa_digital_energy_divide/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── reference/
│
├── docs/
│   ├── digital_economic_analysis.md
│   ├── electricity_access_analysis.md
│   ├── internet_usage_analysis.md
│   └── mobile_connectivity_analysis.md
│
├── figures/
│   ├── comparisons/
│   ├── electricity/
│   ├── internet/
│   └── mobile/
│
├── notebooks/
│   ├── 01_electricity_access.ipynb
│   ├── 02_mobile_connectivity.ipynb
│   ├── 03_internet_usage.ipynb
│   ├── 04_digital_economic_analysis.ipynb
│   └── project_setup.ipynb
│
├── requirements.txt
└── README.md
```

### Installation and Setup

**1. Clone the GitHub repository**

```bash
git clone https://github.com/isdora-innodems/data-analytics-portfolio.git
```

**2. Navigate to the project directory**

```bash
cd data-analytics-portfolio/africa_digital_energy_divide
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

### Running the Dashboard

From the `africa_digital_energy_divide` project directory, run:

```bash
streamlit run dashboard/app.py
```

The dashboard uses project-relative paths to load the processed datasets from `data/processed/`.

### Dashboard Features

The interactive Streamlit dashboard brings together the three main indicators and the economic analysis.

**1. Project overview**

Displays summary metrics and information about the datasets used in the analysis.

**2. Interactive electricity access map**

- Displays electricity access across African countries.
- Includes an animation covering 2000–2024.
- Allows users to explore changes over time.

**3. Selected-country trend analysis**

Selecting a country on the map updates its historical trend charts for:
- Electricity access.
- Mobile cellular subscriptions.
- Internet usage.

**4. Country comparisons**

Allows users to select multiple countries and compare changes between the beginning and end of the available comparison periods.

**5. Economic and digital divide analysis**

An interactive bubble scatter plot explores the relationship between internet usage and GDP per capita in 2024. Bubble size represents population, while colour represents geographical region.

### Key Analytical Findings

The analysis identifies substantial improvements in electricity access, mobile connectivity and internet usage across Africa, although progress has been uneven.

Some notable findings include:

- **Electricity access:** Eswatini, Rwanda and Kenya recorded some of the largest improvements between 2000 and 2024.
- **Mobile connectivity:** Mobile cellular subscriptions increased considerably across the countries analysed. However, subscription rates vary, and the latest complete comparison year is 2022.
- **Internet usage:** Morocco, Libya and Seychelles recorded some of the largest increases in internet usage between 2000 and 2024.
- **Regional differences:** Northern and Southern Africa generally recorded higher internet usage than several other African regions in 2024.
- **Economic relationship:** The 2024 analysis shows a positive association between GDP per capita and internet usage, although this does not establish a causal relationship.

Detailed findings are available in the individual reports under `docs/`.

### Data Limitations and Interpretation

- Missing observations are retained as missing values rather than automatically converted to zero.
- The latest available year varies by indicator.
- Electricity and internet comparisons cover 2000–2024, while mobile comparisons use 2000–2022.
- Mobile cellular subscriptions per 100 people measure subscriptions, not the percentage of individuals who own or use mobile phones. Values can therefore exceed 100.
- Regional averages are unweighted country averages and should not be interpreted as population-weighted estimates.
- The GDP per capita and internet usage comparison includes countries with complete observations for the selected year.
- The observed relationship between economic development and internet usage should not be interpreted as proof of causation.

### Project Outputs

The project includes:

- Four analytical Jupyter notebooks.
- Four supporting analytical reports.
- Processed datasets for the three main indicators and economic analysis.
- Interactive HTML visualisations.
- A Streamlit dashboard combining the main findings.

### Acknowledgements

This project was completed under the **Zarnite Data Analyst Internship**.

The World Bank's World Development Indicators database provided the primary data used in the analysis.