# Electricity Access Across Africa (2000–2024)

**Project:** Africa's Digital and Energy Divide  
**Data source:** World Bank World Development Indicators  
**Indicator:** Access to electricity (% of population)  
**Indicator code:** `EG.ELC.ACCS.ZS`  
**Analysis period:** 2000–2024  
**Coverage:** 54 African countries

---

## 1. Research question

How has access to electricity changed across Africa since 2000? Which countries and regions have made the greatest progress, and which countries continue to lag behind?

This analysis examines electricity-access levels across African countries, changes between 2000 and 2024, and differences between the five African regions.

## 2. Data source and indicator

The analysis uses the World Bank World Development Indicators indicator `EG.ELC.ACCS.ZS`, which measures access to electricity as a percentage of the population.

Data were retrieved through the World Bank API for the 54 countries in the project's country reference dataset. Country names, ISO3 codes and regional classifications were retained.

The indicator measures access to electricity, not its reliability, affordability, quality or consumption. Therefore, a high access percentage does not necessarily mean that electricity services are uninterrupted or affordable.

## 3. Data preparation and quality checks

The raw extraction contained:

- 3,532 country-year records.
- 54 African countries.
- Annual observations extending from 1960 to 2025.
- 1,561 non-missing electricity-access observations.
- 1,971 missing observations.
- No duplicate country-year records.

After cleaning, there were no missing country names, ISO3 codes, region labels or year values. All observed electricity-access values were within the expected 0–100% range.

Missing observations were retained as missing values. They were not replaced with zero or automatically interpolated.

### Data coverage

| Year or period | Countries with observations |
|---|---:|
| 2000 | 51 |
| 2001 | 51 |
| 2002–2006 | 52 per year |
| 2007–2024 | 54 per year |
| 2025 | 0 |

The latest year with observations for all 54 countries was **2024**. This was therefore selected for the cross-country ranking and choropleth map.

The comparison of 2000 and 2024 covers 51 countries because Guinea-Bissau, Liberia and South Sudan did not have observations in 2000. These countries were excluded from that particular comparison rather than being assigned zero access.

## 4. Electricity access across countries in 2024

The 2024 choropleth map reveals considerable variation in electricity access across Africa.

Six countries recorded 100% electricity access:

- Algeria
- Egypt
- Mauritius
- Morocco
- Seychelles
- Tunisia

Other countries with relatively high access included Cabo Verde (98.4%), Gabon (95.1%), Ghana (91.9%), Comoros (91.7%) and South Africa (90.2%).

The five countries with the lowest reported access were:

| Country | Access in 2024 |
|---|---:|
| South Sudan | 5.4% |
| Chad | 13.4% |
| Malawi | 15.6% |
| Central African Republic | 18.2% |
| Burundi | 20.1% |

The map shows a broad pattern of higher access across much of North Africa, while several countries in Central, Eastern and other parts of the continent have substantially lower access. However, there are important differences between countries within each region.

## 5. Country-level progress between 2000 and 2024

Country-level progress was calculated using:

**Change in percentage points = 2024 access (%) − 2000 access (%)**

Percentage points are used because electricity access is already expressed as a percentage.

### Countries with the greatest improvements

| Country | Change in access |
|---|---:|
| Eswatini | +68.9 pp |
| Rwanda | +65.8 pp |
| Kenya | +61.8 pp |
| Lesotho | +56.3 pp |
| Botswana | +53.7 pp |
| Somalia | +52.3 pp |
| Comoros | +51.9 pp |
| Ghana | +48.2 pp |
| Uganda | +47.9 pp |
| Senegal | +45.2 pp |

Eswatini recorded the largest improvement among the 51 countries with comparable data. Rwanda and Kenya also made substantial gains.

Four East African countries—Rwanda, Kenya, Somalia and Uganda—appeared in the top ten for improvement. Eswatini, Lesotho and Botswana represented Southern Africa.

It is important to distinguish between improvement and current access. For example, Somalia recorded a substantial increase but its electricity-access level in 2024 was still 54.4%. A country can make considerable progress while remaining below countries with higher current access.

### Country with a net decline

Libya was the only country in the 51-country comparison with a net decline:

- 2000: 99.8%
- 2024: 77.4%
- Change: **−22.4 percentage points**

Its annual series shows a sustained decline from 2000 to 2018, when the reported value reached 67.0%. The series then shows a recovery, reaching 77.4% in 2024.

The data show this pattern but do not, by themselves, establish its cause. No causal explanation is made here.

## 6. Regional comparison

Regional averages were calculated as unweighted means of the available country observations in each region and year.

### Regional averages in 2000 and 2024

| Region | 2000 average | 2024 average | Change |
|---|---:|---:|---:|
| Central | 33.52% | 52.50% | +18.98 pp |
| East | 26.29% | 56.67% | +30.38 pp |
| North | 80.62% | 90.57% | +9.95 pp |
| Southern | 32.02% | 75.92% | +43.90 pp |
| West | 26.56% | 57.89% | +31.33 pp |

Southern Africa recorded the largest increase in its regional average, at approximately 43.90 percentage points. West Africa increased by 31.33 points and East Africa by 30.38 points.

North Africa had the highest regional average in 2024, at approximately 90.57%, but recorded the smallest increase. Its already high starting average in 2000 is important context when interpreting this smaller change.

Central Africa had the lowest 2024 regional average, at 52.50%. West Africa's 2024 average (57.89%) was slightly higher than East Africa's (56.67%).

These are unweighted country averages. Each country contributes equally, regardless of its population size.

### Year-to-year variation

All five regional averages were higher in 2024 than in 2000. However, the annual series did not increase continuously. Every region experienced at least one year in which its average declined from the previous year.

| Region | Number of year-on-year declines |
|---|---:|
| Central | 2 |
| East | 2 |
| North | 3 |
| Southern | 3 |
| West | 4 |

The most accurate description is therefore that regional electricity access followed an **overall upward trend**, rather than increasing steadily every year.

## 7. Main findings

1. Electricity access varied considerably across countries in 2024. Six countries recorded 100% access, while South Sudan had the lowest reported value at 5.4%.
2. Several countries made substantial progress between 2000 and 2024. Eswatini recorded the largest increase (+68.9 percentage points), followed by Rwanda (+65.8) and Kenya (+61.8).
3. Progress and current access are different measures. A large increase does not necessarily mean that a country has reached a high level of access.
4. Southern Africa recorded the largest increase in its unweighted regional average, at 43.90 percentage points.
5. North Africa had the highest regional average in 2024, while Central Africa had the lowest.
6. Libya was the only country in the comparable 51-country sample with a net decline between 2000 and 2024.
7. Regional progress was not uninterrupted. All five regions experienced at least one year-on-year decline.

## 8. Limitations

- The country-level comparison from 2000 to 2024 covers 51 countries, not all 54, because three countries lack a 2000 observation.
- The 2024 map and ranking cover all 54 countries.
- Regional averages are unweighted and do not represent population-weighted regional access rates.
- Missing values were not treated as zero or automatically interpolated.
- The indicator measures access, not reliability, affordability, quality or consumption.
- The observed trends do not independently establish the causes of changes in electricity access.
- World Bank estimates may be subject to source-specific estimation and revision practices.

## 9. Figures produced

The electricity analysis produced four visualisations:

1. **2024 electricity-access choropleth map** – compares electricity-access levels across the 54 countries.
2. **Top 10 countries by improvement (2000–2024)** – horizontal bar chart showing the largest percentage-point increases.
3. **Regional electricity-access trend (2000–2024)** – line chart comparing the five regional averages over time.
4. **Animated electricity-access choropleth (2000–2024)** – map with a year slider showing changes in country-level access over time.

Interactive versions should be retained as HTML files so that Plotly hover information and animation controls remain available.

## 10. Conclusion

Between 2000 and 2024, electricity access increased across all five African regional averages, although the pace and level of access differed substantially.

Southern Africa recorded the largest increase in its unweighted regional average, while North Africa remained the highest-access region in 2024. At country level, Eswatini, Rwanda and Kenya recorded some of the largest improvements. However, very low access persisted in countries including South Sudan, Chad, Malawi, the Central African Republic and Burundi.

The findings demonstrate why both **current access levels** and **changes over time** must be considered when assessing the electricity divide across Africa.

---

## Appendix: analysis datasets

The analysis used the following Python dataframes:

- `electricity_clean_df` – cleaned country-level electricity data.
- `electricity_analysis_df` – analysis-period data for 2000–2024.
- `electricity_2024` – country-level electricity-access data for 2024.
- `electricity_comparison` – country-level comparison between 2000 and 2024.
- `regional_electricity` – regional annual averages.

The country reference file is `data/reference/africa_country_regions.csv`.
