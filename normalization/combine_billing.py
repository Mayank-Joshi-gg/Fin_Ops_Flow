import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

AWS_FILE = BASE_DIR / "data/processed/aws/aws_focus.parquet"
AZURE_FILE = BASE_DIR / "data/processed/azure/azure_focus.parquet"

OUTPUT_FILE = BASE_DIR / "data/processed/unified_focus.parquet"


def combine_billing_data():

    print("\nLoading normalized billing data...")

    aws = pd.read_parquet(AWS_FILE)
    azure = pd.read_parquet(AZURE_FILE)

    print("AWS records:", len(aws))
    print("Azure records:", len(azure))

    if set(aws.columns) != set(azure.columns):
        raise ValueError("AWS and Azure columns do not match!")

    azure = azure[aws.columns]

    print("\nCombining AWS and Azure data...")

    unified = pd.concat(
        [aws, azure],
        ignore_index=True
    )

    if unified.isnull().any().any():
        raise ValueError("Missing values found in unified data!")

    unified.to_parquet(
        OUTPUT_FILE,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

    print("\nUnified billing data created successfully!")

    print("Total records:", len(unified))

    print("\nProvider-wise records:")
    print(unified["ProviderName"].value_counts())

    print("\nProvider-wise costs:")
    print(
        unified.groupby("ProviderName")["BilledCost"]
        .sum()
        .round(2)
    )

    print("\nService-wise costs:")
    print(
        unified.groupby("ServiceCategory")["BilledCost"]
        .sum()
        .round(2)
    )

    print("\nTotal Cloud Cost:",
          round(unified["BilledCost"].sum(), 2))

    print("\nUnified Data Preview:")
    print(unified.head().to_string(index=False))

    print("\nSaved file:", OUTPUT_FILE)


if __name__ == "__main__":
    combine_billing_data()
