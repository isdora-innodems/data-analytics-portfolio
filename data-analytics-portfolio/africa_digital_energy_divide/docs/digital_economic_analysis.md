# Digital and Economic Analysis: GDP per Capita, Population and Internet Usage in Africa

## 1. Introduction

This analysis examines the relationship between internet usage and GDP per capita across African countries. It also considers population size to show the relative scale of each country's population.

The objective is to investigate whether countries with higher GDP per capita generally have higher levels of internet usage and identify differences between African regions.

The analysis covers the period **2000–2024**, with the bubble scatter plot focusing on the latest common year, **2024**.

## 2. Data Sources

The data was obtained from the World Bank Open Data using the following indicators:

| Indicator | World Bank Indicator Code | Description |
|---|---|---|
| GDP per capita | `NY.GDP.PCAP.CD` | GDP per capita in current US dollars |
| Population | `SP.POP.TOTL` | Total population |
| Internet usage | `IT.NET.USER.ZS` | Individuals using the Internet as a percentage of the population |

The analysis covers 54 African countries and uses the existing country-region reference dataset to classify countries into five regions: North, West, East, Central and Southern Africa.

## 3. Data Collection and Preparation

### 3.1 GDP per Capita

GDP per capita data was retrieved from the World Bank's downloadable dataset after the API was unavailable during collection.

The extracted dataset contained:

- 1,350 records.
- 54 African countries.
- 25 years, from 2000 to 2024.
- 30 missing GDP per capita observations.
- No duplicate country-year records.
- No negative or zero GDP per capita values.

The missing observations were associated with Eritrea and South Sudan. Missing values were retained rather than replaced with estimates.

### 3.2 Population

Population data was retrieved from the World Bank for the same countries and period.

The dataset contained:

- 1,350 records.
- 54 African countries.
- 25 years, from 2000 to 2024.
- No missing observations.
- No duplicate country-year records.
- No negative or zero population values.

All 54 countries had complete population records for the study period.

### 3.3 Combining the Datasets

The GDP per capita and population datasets were merged with the previously cleaned internet usage dataset using `ISO3` and `Year` as matching keys.

The resulting combined dataset contained 1,350 records and seven columns:

- Country
- ISO3
- Region
- Year
- Internet_Usage
- GDP_Per_Capita
- Population

The combined dataset covered all 54 countries from 2000 to 2024.

Missing values were not imputed. For the 2024 bubble plot, countries without complete internet usage, GDP per capita and population observations were excluded.

## 4. Bubble Scatter Plot

The visualisation examines the relationship between GDP per capita and internet usage in 2024.

**Chart configuration:**

- X-axis: GDP per capita (current US$).
- Y-axis: Individuals using the Internet (% of population).
- Bubble size: Total population.
- Bubble colour: African region.
- GDP per capita axis: Logarithmic scale.
- Country names and indicator values: Available through hover information.

The 2024 dataset initially contained 54 countries. After excluding countries with missing values in the required indicators, **50 countries** remained in the bubble plot.

The chart was saved as:

`figures/comparisons/internet_usage_vs_gdp_per_capita_2024.html`

## 5. Key Findings

### 5.1 Relationship Between GDP per Capita and Internet Usage

The bubble plot suggests a positive relationship between GDP per capita and internet usage. Countries with higher GDP per capita generally tend to have higher internet usage.

However, the relationship is not uniform. Some countries demonstrate relatively high internet usage despite having more modest GDP per capita.

The visualisation shows an association and does not establish that higher income directly causes greater internet usage.

### 5.2 Regional Patterns

- **North Africa:** Countries generally cluster towards higher internet usage, with values approximately between 75% and 91%.
- **Southern Africa:** Several countries also record relatively high internet usage, approximately between 52% and 78%.
- **Central and East Africa:** These regions show wider variation in internet usage.
- **West Africa:** The region spans a broad range, from Cabo Verde at approximately 75% to Niger at approximately 16%.

These differences highlight the uneven distribution of internet usage across African countries and regions.

### 5.3 Notable Countries

- Morocco records the highest internet usage shown, at approximately 91%.
- Seychelles also records high usage, at approximately 88%.
- Burundi and Uganda are among the countries at the lower end, with approximately 9% internet usage.

## 6. Limitations

1. **Missing observations:** Four countries were excluded from the 2024 bubble plot because of missing internet usage observations. The chart therefore represents 50 of the 54 African countries.
2. **GDP measurement:** GDP per capita is measured in current US dollars. It does not adjust for differences in purchasing power or inflation across countries.
3. **Logarithmic scale:** The GDP per capita axis uses a logarithmic scale. Equal horizontal distances represent proportional rather than equal dollar differences.
4. **Bubble overlap:** Countries with similar values may overlap, making individual observations harder to compare.
5. **Association versus causation:** The chart identifies a visual relationship between GDP per capita and internet usage but does not establish causality.
6. **Population representation:** Bubble size represents total population, not the number of internet users.

## 7. Conclusion

The analysis suggests that higher GDP per capita is generally associated with higher internet usage across African countries, although important exceptions exist.

Regional differences remain visible, with North African countries generally recording higher internet usage and greater variation across several other regions.

The bubble plot provides an overview of the relationship between economic output per person, population size and internet usage in 2024. It contributes to understanding the economic and digital divide across Africa, while recognising that income alone does not explain differences in internet usage.

## 8. Data and Output Files

**Processed datasets:**

- `data/processed/gdp_per_capita_2000_2024.csv`
- `data/processed/population_2000_2024.csv`
- `data/processed/internet_usage_2000_2024.csv`

**Visualisation:**

- `figures/comparisons/internet_usage_vs_gdp_per_capita_2024.html`

**Notebook:**

- `notebooks/04_digital_economic_analysis.ipynb`

**Primary source:** World Bank Open Data — https://data.worldbank.org/
