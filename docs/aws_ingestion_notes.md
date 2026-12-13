# AWS Billing Data Ingestion

## 1. Introduction

The AWS ingestion module is responsible for reading raw AWS billing data and preparing it for further processing.

## 2. Input Data

The input file is:

data/raw/aws/aws_billing.csv

It contains information about usage dates, resource costs, AWS services, usage types, and resource identifiers.

## 3. Data Processing

The ingestion module performs the following operations:

- Reads the raw CSV file using Pandas.
- Checks whether all required columns are available.
- Converts usage dates into datetime format.
- Converts billing costs into numeric format.
- Removes records with missing required values.
- Removes duplicate records.
- Adds a Provider column with the value AWS.

## 4. Output Data

The cleaned dataset is saved at:

data/processed/aws/aws_billing_clean.csv

The original raw dataset remains unchanged.

## 5. Importance

Data ingestion is the first stage of a data engineering pipeline.

It ensures that raw billing information is available in a structured and usable format for normalization, storage, and analytics.

## 6. Current Limitation

This module currently supports our simplified synthetic AWS billing dataset. Real AWS Cost and Usage Reports may contain additional columns, billing details, and more complex cost information.