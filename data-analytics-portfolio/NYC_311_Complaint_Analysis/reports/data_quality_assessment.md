### Data Quality Assessment 2025 

The 2025 dataset contains 3,655,759 service requests. The missing-value assessment identified six columns with missing observations.

- Location Type had the highest missingness (429,617 records; 11.75%).
- Problem Detail had 84,294 missing values (2.31%).
- Council District had 66,055 missing values (1.81%).
- Closed Date had 54,269 missing values (1.48%).
- Latitude and Longitude each had 50,160 missing values (1.37%).
- Incident Zip had 29,875 missing values (0.82%).

All remaining columns had no missing values.

An investigation of records without a Closed Date found that most were marked In Progress (38,840). However, 6,024 records were marked Closed despite having no closing date. These inconsistencies will be retained and documented rather than automatically corrected.

Geographical validation found that all 50,160 records with missing coordinates were missing both latitude and longitude. No partially missing coordinate pairs, invalid coordinate values, or coordinates outside the broad NYC screening boundaries were identified.

**Preliminary cleaning decisions:**
1. Retain records with missing optional fields.
2. Retain records with missing coordinates for non-geographical analysis.
3. Investigate inconsistent closure information without inventing missing dates.
4. Preserve the original dataset and perform cleaning on a separate processed copy.
5. Exclude records without valid coordinates only from analyses that require geographical positioning.