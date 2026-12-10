NYC 311 Service Requests --- Preliminary Data Cleaning Report
1. Overview
This report summarizes the initial cleaning and validation of the NYC
311 Service Requests dataset for the period 1 January to 31 December
2025. The purpose was to prepare a consistent dataset for exploratory
data analysis while preserving the original information and documenting
potential data-quality issues.
2. Data Preparation
The raw dataset was filtered to include records created during 2025.
Twelve relevant source columns were retained, including request
identifiers, dates, complaint categories, status, borough, and location
fields.

The resulting dataset contains 3,655,759 service requests across the
five boroughs and an additional Unspecified borough category.
3. Cleaning and Validation
The following checks and actions were completed:
- Duplicate records: No duplicate request IDs or complete
  duplicate rows were identified.
- Text consistency: No leading or trailing whitespace was found in
  the checked text fields.
- Complaint categories: Five capitalization variants were
  standardized, reducing the number of distinct category labels from
  198 to 193. Original category values were retained in a separate
  column.
- Missing values: Missing values were retained rather than
  imputed. The most affected fields were Location Type (11.75%),
  Problem Detail (2.31%), Closed Date (1.48%), and coordinates
  (1.37%).
- Closing-date checks: 6,024 records had a Closed status but no
  closing date. A separate flag was added to identify these records.
- Date consistency: 916 records had a closing date earlier than
  their creation date. These records were flagged but not altered or
  removed.
- Borough values: Five borough labels and the Unspecified
  category were retained. No missing borough values were found.
4. Output and Status
The cleaned dataset was saved as:

data/processed/nyc_311_cleaned_2025.csv

The exported file was reloaded and validated. It retained the expected
3,655,759 rows and 15 columns, with no duplicate request IDs and the
expected quality-flag counts.
5. Notes for Further Analysis
Missing values and flagged date inconsistencies will be handled
according to the needs of each analysis. Records without coordinates
will remain in the overall dataset but will be excluded from analyses
that require geographical locations. The Unspecified borough category
will be retained in overall summaries and excluded only where
comparisons specifically require the five named boroughs.

Status: Initial data cleaning and export validation completed. The
dataset is ready for exploratory data analysis, with the identified
limitations documented