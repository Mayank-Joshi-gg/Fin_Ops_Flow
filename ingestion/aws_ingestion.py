import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data/raw/aws/aws_billing.csv"
OUTPUT_DIR = BASE_DIR / "data/processed/aws"
OUTPUT_FILE = OUTPUT_DIR / "aws_billing_clean.csv"

REQUIRED_COLUMNS = [
    "lineItem/UsageStartDate",
    "lineItem/UnblendedCost",
    "lineItem/ProductCode",
    "lineItem/UsageType",
    "lineItem/ResourceId"
]


def ingest_aws_data():

    print("Starting AWS billing ingestion...")

    data = pd.read_csv(INPUT_FILE)

    print("Original records:", len(data))

    for column in REQUIRED_COLUMNS:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")

    data["lineItem/UsageStartDate"] = pd.to_datetime(
        data["lineItem/UsageStartDate"], errors="coerce"
    )

    data["lineItem/UnblendedCost"] = pd.to_numeric(
        data["lineItem/UnblendedCost"], errors="coerce"
    )

    data = data.dropna(subset=REQUIRED_COLUMNS)

    data = data.drop_duplicates()

    data["Provider"] = "AWS"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    data.to_csv(OUTPUT_FILE, index=False)

    print("\nAWS ingestion completed!")
    print("Clean records:", len(data))
    print("Removed records:", 1000 - len(data))
    print("Total AWS cost:", round(data["lineItem/UnblendedCost"].sum(), 2))
    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    ingest_aws_data()