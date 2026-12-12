import pandas as pd
import numpy as np
import os

os.makedirs("data/raw/aws", exist_ok=True)
os.makedirs("data/raw/azure", exist_ok=True)

np.random.seed(42)

dates = pd.date_range("2026-11-01", periods=30)

aws_data = pd.DataFrame({
    "lineItem/UsageStartDate": np.random.choice(dates, 1000),
    "lineItem/UnblendedCost": np.random.uniform(10, 500, 1000),
    "lineItem/ProductCode": np.random.choice(
        ["AmazonEC2", "AmazonS3", "AmazonRDS"], 1000
    ),
    "lineItem/UsageType": np.random.choice(
        ["Compute", "Storage", "Database"], 1000
    ),
    "lineItem/ResourceId": [
        f"aws-resource-{i}" for i in range(1000)
    ]
})

azure_data = pd.DataFrame({
    "Date": np.random.choice(dates, 1000),
    "Cost": np.random.uniform(10, 500, 1000),
    "ServiceName": np.random.choice(
        ["Virtual Machines", "Storage", "SQL Database"], 1000
    ),
    "ResourceId": [
        f"azure-resource-{i}" for i in range(1000)
    ]
})

aws_data.to_csv("data/raw/aws/aws_billing.csv", index=False)
azure_data.to_csv("data/raw/azure/azure_billing.csv", index=False)

print("AWS billing data generated successfully!")
print("Azure billing data generated successfully!")

print("\nAWS Data:")
print(aws_data.head())

print("\nAzure Data:")
print(azure_data.head())

print("\nAWS Records:", len(aws_data))
print("Azure Records:", len(azure_data))