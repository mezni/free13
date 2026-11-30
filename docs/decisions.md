# Architecture and Data Decisions

## ADR-001: Preserve Raw Data

Decision:
Never modify the original source dataset.

Reason:
Preserve data lineage and reproducibility.

## ADR-002: Convert TotalCharges to Numeric

Decision:
Convert TotalCharges using pandas.to_numeric.

Reason:
The original column can contain whitespace values.

## ADR-003: Handle Zero-Tenure Customers

Decision:
Set missing TotalCharges to zero when tenure is zero.

Reason:
A customer with zero completed months can legitimately
have zero accumulated charges.

## ADR-004: Do Not Impute All Missing Values During Cleaning

Decision:
Keep unresolved missing values for the model preprocessing stage.

Reason:
Learned preprocessing statistics must be fitted using
training data only to avoid data leakage.

## ADR-005: Remove Exact Duplicate Records

Decision:
Remove exact duplicate rows.

Reason:
Prevent repeated observations from unnecessarily
influencing the dataset.
