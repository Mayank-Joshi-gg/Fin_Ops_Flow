import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

FILES = {
    "AWS": BASE_DIR / "data/processed/aws_quality_checked.csv",
    "Azure": BASE_DIR / "data/processed/azure_quality_checked.csv"
}


def convert_to_parquet(name, csv_file):

    print("\nConverting", name, "data...")

    parquet_file = csv_file.with_suffix(".parquet")

    data = pd.read_csv(csv_file)

    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")

    data.to_parquet(
        parquet_file,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

    converted_data = pd.read_parquet(parquet_file)

    csv_size = csv_file.stat().st_size / 1024
    parquet_size = parquet_file.stat().st_size / 1024

    print("Original records:", len(data))
    print("Parquet records:", len(converted_data))
    print("CSV size:", round(csv_size, 2), "KB")
    print("Parquet size:", round(parquet_size, 2), "KB")

    print("Saved:", parquet_file.name)


def main():

    for name, file in FILES.items():

        if not file.exists():
            raise FileNotFoundError(f"File not found: {file}")

        convert_to_parquet(name, file)

    print("\nCSV to Parquet conversion completed!")


if __name__ == "__main__":
    main()