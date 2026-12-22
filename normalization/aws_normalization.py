import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data/processed/aws_quality_checked.parquet"

OUTPUT_DIR = BASE_DIR / "data/processed/aws"
OUTPUT_FILE = OUTPUT_DIR / "aws_focus.parquet"


def normalize_aws():

    print("\nStarting AWS FOCUS normalization...")

    data = pd.read_parquet(INPUT_FILE)

    normalized = pd.DataFrame()

    normalized["BillingPeriodStart"] = (
        data["Date"].dt.to_period("M").dt.start_time
    )

    normalized["BillingPeriodEnd"] = (
        data["Date"].dt.to_period("M").dt.end_time
    )

    normalized["ChargePeriodStart"] = data["Date"]

    normalized["ChargePeriodEnd"] = (
        data["Date"] + pd.Timedelta(days=1)
    )

    normalized["ProviderName"] = "AWS"

    normalized["PublisherName"] = "Amazon Web Services"

    normalized["ServiceName"] = data["ServiceName"]

    service_mapping = {
        "AmazonEC2": "Compute",
        "AmazonS3": "Storage",
        "AmazonRDS": "Database"
    }

    normalized["ServiceCategory"] = (
        data["ServiceName"].map(service_mapping)
    )

    normalized["ResourceId"] = data["ResourceId"]

    normalized["BillingCurrency"] = "USD"

    normalized["BilledCost"] = data["Cost"]

    normalized["EffectiveCost"] = data["Cost"]

    normalized["ChargeCategory"] = "Usage"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    normalized.to_parquet(
        OUTPUT_FILE,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

    print("\nAWS normalization completed!")

    print("Original records:", len(data))
    print("Normalized records:", len(normalized))

    print("\nFOCUS Data Preview:")
    print(normalized.head().to_string(index=False))

    print("\nService Categories:")
    print(normalized["ServiceCategory"].value_counts())

    print("\nTotal Billed Cost:",
          round(normalized["BilledCost"].sum(), 2))

    print("\nTotal Effective Cost:",
          round(normalized["EffectiveCost"].sum(), 2))

    print("\nSaved file:", OUTPUT_FILE)


if __name__ == "__main__":
    normalize_aws()
