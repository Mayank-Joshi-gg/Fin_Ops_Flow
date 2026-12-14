# Azure Billing Data Ingestion

## 1. Introduction

The Azure ingestion module reads raw Azure billing information and prepares it for further processing.

## 2. Input Data

The input file is:

data/raw/azure/azure_billing.csv

It contains billing dates, costs, service names, and resource identifiers.

## 3. Data Processing

The ingestion module performs these operations:

- Reads Azure billing CSV using Pandas.
- Checks the availability of required columns.
- Converts dates into datetime format.
- Converts costs into numeric format.
- Removes records with missing required values.
- Removes duplicate records.
- Adds a Provider column with the value Azure.

## 4. Output Data

The cleaned dataset is saved at:

data/processed/azure/azure_billing_clean.csv

The original raw dataset remains unchanged.

## 5. Importance

Data ingestion prepares raw billing information for analysis.

It helps maintain clean and structured data before normalization and database storage.

## 6. Current Limitation

This module currently supports our simplified synthetic Azure billing dataset. Real Azure Cost Management exports contain additional billing fields and more complex cost information.