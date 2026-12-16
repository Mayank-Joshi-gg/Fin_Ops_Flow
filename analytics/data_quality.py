
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

AWS_FILE = BASE_DIR / "data/processed/aws/aws_billing_clean.csv"
AZURE_FILE = BASE_DIR / "data/processed/azure/azure_billing_clean.csv"

OUTPUT_DIR = BASE_DIR / "data/processed"

def clean_data(data, provider):

    print("\nChecking", provider, "data...")

    original_count = len(data)

    data = data.dropna()

    data = data.drop_duplicates()

    data = data[data["Cost"] >= 0]

    data = data[data["ResourceId"].astype(str).str.strip() != ""]

    data = data[data["ServiceName"].astype(str).str.strip() != ""]

    data = data.dropna(subset=["Date"])

    print("Original records:", original_count)
    print("Final records:", len(data))
    print("Removed records:", original_count - len(data))

    return data

def main():

    aws = pd.read_csv(AWS_FILE)
    azure = pd.read_csv(AZURE_FILE)

    aws = aws.rename(columns={
    "lineItem/UsageStartDate": "Date",
    "lineItem/UnblendedCost": "Cost",
    "lineItem/ProductCode": "ServiceName",
    "lineItem/ResourceId": "ResourceId"
    })
    aws["Date"] = pd.to_datetime(aws["Date"], errors="coerce")
    azure["Date"] = pd.to_datetime(azure["Date"], errors="coerce")

    aws["Cost"] = pd.to_numeric(aws["Cost"], errors="coerce")
    azure["Cost"] = pd.to_numeric(azure["Cost"], errors="coerce")

    aws = clean_data(aws, "AWS")
    azure = clean_data(azure, "Azure")

    aws["Provider"] = "AWS"
    azure["Provider"] = "Azure"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    aws.to_csv(OUTPUT_DIR / "aws_quality_checked.csv", index=False)
    azure.to_csv(OUTPUT_DIR / "azure_quality_checked.csv", index=False)

    print("\nData quality checking completed!")

    print("\nAWS Total Cost:", round(aws["Cost"].sum(), 2))
    print("Azure Total Cost:", round(azure["Cost"].sum(), 2))

    print("\nAWS Records:", len(aws))
    print("Azure Records:", len(azure))

if __name__ == "__main__":
    main()