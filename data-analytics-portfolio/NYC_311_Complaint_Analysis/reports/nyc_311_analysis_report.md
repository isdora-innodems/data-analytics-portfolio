# NYC 311 Service Requests: A Borough-Level and Spatiotemporal Analysis

## 1. Introduction

New York City's 311 service request system provides residents with a channel for reporting non-emergency issues and requesting municipal services. These requests provide useful data for examining the types of issues reported, their geographical distribution, and the timing of submissions.

This project analyses NYC 311 service requests recorded during the 2025 calendar year. It focuses on differences in complaint categories across the five boroughs, the geographical distribution of requests, and temporal patterns by weekday and hour.

### Project objectives

1. Identify the most frequently reported complaint categories in each NYC borough.
2. Examine the geographical distribution of service requests using latitude and longitude.
3. Analyse how request submissions vary across weekdays and hours.

## 2. Dataset and Methodology

### 2.1 Data source

The dataset was obtained from NYC Open Data:

[311 Service Requests from 2020 to Present](https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9)

- **Dataset ID:** `erm2-nwe9`
- **Download date:** 8 December 2026
- **Download time:** 14:03
- **Analysis period:** 1 January 2025 – 31 December 2025

The analysis uses records created during the 2025 calendar year, selected using the `Created Date` field.

### 2.2 Data preparation

The original downloaded dataset contained 3,655,760 records. Filtering by the `Created Date` field produced 3,655,759 records for 2025. The remaining record was dated 1 January 2026 and was excluded from the analysis.

The cleaned dataset contained 15 columns, including request identifiers, creation and closing dates, complaint categories, boroughs, request statuses, and geographical coordinates.

The preparation process included:

- Converting creation and closing dates into datetime format.
- Filtering records to the 2025 calendar year.
- Checking for duplicate request identifiers and duplicate rows.
- Standardising five confirmed complaint-category capitalization variants, reducing the number of distinct category labels from 198 to 193.
- Assessing missing values and retaining them where appropriate rather than introducing unsupported replacements.
- Creating quality flags for records marked Closed without a closing date and records with closing dates preceding creation dates.

The final cleaned dataset contained 3,655,759 records and 15 columns. No duplicate request identifiers or duplicate complete rows were identified.

### 2.3 Data quality considerations

All 365 calendar days and 12 months were represented in the dataset.

The missing-value assessment identified the following:

| Column | Missing records | Percentage |
|---|---:|---:|
| Location Type | 429,617 | 11.75% |
| Problem Detail | 84,294 | 2.31% |
| Closed Date | 54,269 | 1.48% |
| Latitude and Longitude | 50,160 | 1.37% |
| Incident Zip | 29,875 | 0.82% |

The main analysis fields, including request identifiers, creation dates, complaint categories, statuses, and borough classifications, had no missing values.

Records with missing optional information were retained in the cleaned dataset. Missing geographical coordinates were excluded only from geographical visualisation, while missing values in other optional fields were left unchanged rather than filled with assumed values.

A total of 2,608 records were classified as `Unspecified` borough. These records were retained in the full dataset but excluded from comparisons specifically involving the five boroughs. An `Unspecified` classification was treated as a distinct category rather than as a missing value.

Some records also had inconsistent closing-date information. Specifically, 6,024 records were marked Closed without a closing date, while 916 records had a closing date earlier than their creation date. These inconsistencies were retained and flagged rather than corrected using assumptions.

Overall, the dataset was considered suitable for further analysis, provided that missing information, unspecified boroughs, and date inconsistencies were taken into account when interpreting the findings.

## 3. Findings: Complaint Categories by Borough

### 3.1 Overall complaint patterns

The cleaned dataset contained 193 distinct complaint categories.

The ten most frequently reported categories across the dataset were:

| Complaint category | Requests |
|---|---:|
| Illegal Parking | 577,257 |
| Noise - Residential | 463,349 |
| HEAT/HOT WATER | 315,948 |
| Noise - Street/Sidewalk | 173,049 |
| Blocked Driveway | 172,723 |
| Unsanitary Condition | 117,761 |
| Water System | 76,715 |
| Plumbing | 72,668 |
| Street Condition | 70,330 |
| Abandoned Vehicle | 67,903 |

Illegal Parking was the most frequently reported category, followed by Noise - Residential and HEAT/HOT WATER.

### 3.2 Top five complaint categories in each borough

The borough-level analysis excluded records classified as Unspecified. The following table presents the five most frequently reported complaint categories in each borough, together with their counts and percentage shares of that borough's total requests.

| Borough | Complaint category | Requests | Share of borough requests |
|---|---|---:|---:|
| Bronx | Noise - Residential | 209,381 | 25.02% |
| Bronx | HEAT/HOT WATER | 112,368 | 13.43% |
| Bronx | Illegal Parking | 84,418 | 10.09% |
| Bronx | Noise - Street/Sidewalk | 46,762 | 5.59% |
| Bronx | Unsanitary Condition | 38,833 | 4.64% |
| Brooklyn | Illegal Parking | 228,558 | 21.19% |
| Brooklyn | Noise - Residential | 103,686 | 9.61% |
| Brooklyn | HEAT/HOT WATER | 82,249 | 7.63% |
| Brooklyn | Blocked Driveway | 61,840 | 5.73% |
| Brooklyn | Noise - Street/Sidewalk | 40,689 | 3.77% |
| Manhattan | HEAT/HOT WATER | 76,747 | 10.58% |
| Manhattan | Noise - Residential | 65,335 | 9.01% |
| Manhattan | Illegal Parking | 64,634 | 8.91% |
| Manhattan | Noise - Street/Sidewalk | 52,047 | 7.18% |
| Manhattan | Encampment | 34,723 | 4.79% |
| Queens | Illegal Parking | 182,173 | 20.74% |
| Queens | Noise - Residential | 74,632 | 8.50% |
| Queens | Blocked Driveway | 74,217 | 8.45% |
| Queens | HEAT/HOT WATER | 41,396 | 4.71% |
| Queens | Noise - Street/Sidewalk | 31,339 | 3.57% |
| Staten Island | Illegal Parking | 17,456 | 12.99% |
| Staten Island | Noise - Residential | 10,292 | 7.66% |
| Staten Island | Street Condition | 6,497 | 4.84% |
| Staten Island | Missed Collection | 6,397 | 4.76% |
| Staten Island | Water System | 5,865 | 4.37% |

### 3.3 Interpretation

The results reveal differences in the composition of reported complaints across boroughs.

Noise - Residential appears among the five leading categories in all five boroughs. It is particularly prominent in the Bronx, where it accounts for 25.02% of borough requests.

Illegal Parking is the leading category in Brooklyn, Queens, and Staten Island, and ranks third in both the Bronx and Manhattan. In Manhattan, HEAT/HOT WATER is the leading category, accounting for 10.58% of requests.

Queens has relatively similar shares for Noise - Residential (8.50%) and Blocked Driveway (8.45%). Staten Island's top five also include Street Condition, Missed Collection, and Water System.

These findings demonstrate that the composition of reported service requests differs across boroughs. The percentages represent each category's share of requests within its borough, rather than population-adjusted complaint rates.

![Top complaint categories by borough](../images/complaint_categories_by_borough_heatmap.png)

*Figure 1: Percentage distribution of the leading complaint categories across NYC's five boroughs.*

## 4. Findings: Geographical Distribution

### 4.1 Geographical data coverage

Of the 3,655,759 requests, 3,605,599 contained both latitude and longitude coordinates, representing approximately 98.63% of the dataset.

The remaining 50,160 records (1.37%) lacked geographical coordinates. These records were retained in the cleaned dataset but could not be included in the point map.

### 4.2 Interactive geographical point map

An interactive point map was created using Plotly. To make the visualisation manageable, a reproducible random sample of 50,000 geographically identifiable records was selected using `random_state=42`.

Each point represents one sampled service request, with colours distinguishing the borough classifications.

The map displays requests across all five boroughs. The visual distribution shows notable concentrations of requests in the Bronx, Brooklyn, Manhattan, and Queens, while Staten Island has fewer displayed points.

The map is intended to illustrate the geographical distribution of sampled requests. It does not represent population-adjusted complaint rates or a formal measure of incident density. In addition, the map displays a sample rather than all 3.6 million geographically identifiable records.

[View the Interactive NYC 311 Point Map](https://isdora-innodems.github.io/data-analytics-portfolio/data-analytics-portfolio/NYC_311_Complaint_Analysis/images/nyc_311_point_map_2025.html)

## 5. Findings: Temporal Distribution

### 5.1 Requests by weekday and hour

A weekday-hour heatmap was constructed using the creation timestamps of all 3,655,759 records. The resulting matrix contained seven weekdays and 24 hourly periods, with no missing weekday-hour combinations.

The analysis used the time recorded in the `Created Date` field. Therefore, the results describe when requests were submitted to the 311 system.

### 5.2 Weekday patterns

| Weekday | Requests |
|---|---:|
| Monday | 547,378 |
| Tuesday | 545,351 |
| Wednesday | 536,198 |
| Friday | 532,589 |
| Thursday | 526,156 |
| Saturday | 484,192 |
| Sunday | 483,895 |

Monday recorded the highest total, while Sunday recorded the lowest.

The results indicate that weekday request submissions were generally higher than weekend submissions. These are total submissions across the year, rather than average daily submission rates for each weekday.

### 5.3 Hourly patterns

The five busiest hourly periods were:

| Hour | Requests |
|---|---:|
| 09:00 | 211,434 |
| 10:00 | 217,825 |
| 11:00 | 213,291 |
| 12:00 | 202,895 |
| 13:00 | 198,279 |

The busiest hour overall was 10:00, with 217,825 requests.

The highest individual weekday-hour combination was Monday at 10:00, with 35,264 requests. The lowest was Tuesday at 04:00, with 5,535 requests.

### 5.4 Interpretation

The heatmap shows a clear increase in request submissions during the morning hours on weekdays. Activity generally rises from early morning, reaching higher levels between approximately 08:00 and midday, before gradually declining.

Weekend patterns differ, with relatively greater evening activity, particularly on Saturday around 22:00–23:00. Sunday also displays notable late-evening activity.

These results describe when requests were submitted to the 311 system, rather than necessarily indicating when the underlying incidents occurred.

![NYC 311 requests by weekday and hour](../images/weekday_hour_heatmap.png)

*Figure 2: Distribution of NYC 311 service requests by weekday and hour during 2025.*

## 6. Limitations

Several considerations should guide the interpretation of the findings:

1. **Reporting behaviour:** The number of service requests reflects submissions to the 311 system and does not necessarily represent the actual frequency of underlying incidents.
2. **Population differences:** Borough comparisons use raw request counts and within-borough percentages. They are not adjusted for population size, land area, or differences in reporting behaviour.
3. **Missing geographical information:** Approximately 1.37% of records lacked coordinates and could not be included in the point map.
4. **Map sampling:** The geographical visualisation uses a reproducible random sample of 50,000 records rather than all 3.6 million geographically identifiable records.
5. **Data inconsistencies:** Some records had missing or chronologically inconsistent closing dates. These were retained and flagged rather than corrected using assumptions.
6. **Temporal interpretation:** Creation timestamps indicate when requests were recorded, not necessarily when the reported problems began or occurred.
7. **Weekday totals:** Weekday comparisons use total submissions across the year and are not normalised by the number of occurrences of each weekday.

## 7. Conclusion

This analysis examined 3,655,759 NYC 311 service requests recorded during 2025, focusing on complaint categories across boroughs, geographical distribution, and temporal submission patterns.

Illegal Parking was the most frequently reported complaint category overall. Borough comparisons revealed distinct patterns, including the prominence of Noise - Residential in the Bronx and Illegal Parking in Brooklyn, Queens, and Staten Island.

The geographical point map demonstrated that the dataset provides substantial spatial coverage, with coordinates available for approximately 98.63% of records. A reproducible sample of 50,000 requests was used to illustrate the geographical distribution.

The weekday-hour heatmap revealed higher request submission activity during weekday morning and midday periods, while weekends showed relatively greater evening activity.

Overall, the analysis demonstrates how 311 service request data can be used to identify differences in complaint composition, geographical patterns, and submission timing across New York City. The findings provide an analytical overview of reported service requests while highlighting the importance of accounting for data quality, missing information, sampling, and reporting behaviour.