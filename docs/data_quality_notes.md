
# Data Cleaning and Quality Checks

## 1. Introduction

Data cleaning is an important step in the FinOpsFlow pipeline. It helps identify and handle incorrect, missing, and duplicate billing records.

## 2. Data Sources

The module reads the processed AWS and Azure billing datasets.

## 3. Data Cleaning Operations

The following operations are performed:

- Remove records containing missing values.
- Remove duplicate records.
- Convert billing dates into datetime format.
- Convert costs into numeric values.
- Remove negative costs for this prototype.
- Remove records with empty resource identifiers.
- Remove records with empty service names.

## 4. Common Column Names

AWS and Azure billing columns are converted into a common structure.

| AWS Column | Common Column |
|---|---|
| UsageStartDate | Date |
| UnblendedCost | Cost |
| ProductCode | ServiceName |

Azure already uses these common column names.

## 5. Output Files

The quality-checked datasets are saved as:

- data/processed/aws_quality_checked.csv
- data/processed/azure_quality_checked.csv

## 6. Importance

Data quality checks improve the reliability of billing information before normalization, database storage, and analytics.

## 7. Current Limitation

Negative costs are excluded in this prototype. A production FinOps system should preserve and classify valid credits and refunds separately.
