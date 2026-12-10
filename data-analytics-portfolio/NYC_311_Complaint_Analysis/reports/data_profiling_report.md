# Preliminary Data Profiling Report

## 1. Date Coverage

The downloaded NYC 311 dataset contains 3,655,760 records in total.

The `Created Date` field ranges from 1 January 2025 to 1 January 2026. There are no missing or unparseable creation dates.

After applying the observation period of 1 January 2025 (inclusive) to 1 January 2026 (exclusive), 3,655,759 records remain.

All 12 months of 2025 are represented in the dataset.

- Total records downloaded: 3,655,760
- Records within 2025: 3,655,759
- Records outside 2025: 1
- Missing creation dates: 0
- Months represented: 12 out of 12

The record created exactly at midnight on 1 January 2026 falls outside the study period and will be excluded from the 2025 analysis.

**Preliminary conclusion:** The downloaded dataset has coverage across all 12 months of 2025. Further profiling is required to assess daily coverage, missing values, duplicate records and other data quality issues.