import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data/raw/azure/azure_billing.csv"
OUTPUT_DIR = BASE_DIR / "data/processed/azure"
OUTPUT_FILE = OUTPUT_DIR / "azure_billing_clean.csv"

REQUIRED_COLUMNS = [
    "Date",
    "Cost",
    "ServiceName",
    "ResourceId"
]


def ingest_azure_data():

    print("Starting Azure billing ingestion...")

    data = pd.read_csv(INPUT_FILE)

    print("Original records:", len(data))

    for column in REQUIRED_COLUMNS:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")

    data["Date"] = pd.to_datetime(
        data["Date"], errors="coerce"
    )

    data["Cost"] = pd.to_numeric(
        data["Cost"], errors="coerce"
    )

    data = data.dropna(subset=REQUIRED_COLUMNS)

    data = data.drop_duplicates()

    data["Provider"] = "Azure"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    data.to_csv(OUTPUT_FILE, index=False)

    print("\nAzure ingestion completed!")
    print("Clean records:", len(data))
    print("Removed records:", len(pd.read_csv(INPUT_FILE)) - len(data))
    print("Total Azure cost:", round(data["Cost"].sum(), 2))
    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    ingest_azure_data()