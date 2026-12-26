import pandas as pd
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

FILES = {
    "AWS Raw Data": "data/raw/aws/aws_billing.csv",
    "Azure Raw Data": "data/raw/azure/azure_billing.csv",
    "AWS Clean Data": "data/processed/aws_quality_checked.csv",
    "Azure Clean Data": "data/processed/azure_quality_checked.csv",
    "AWS FOCUS Data": "data/processed/aws/aws_focus.parquet",
    "Azure FOCUS Data": "data/processed/azure/azure_focus.parquet",
    "Unified FOCUS Data": "data/processed/unified_focus.parquet",
    "Large Benchmark Data": "data/processed/large_billing_data.parquet"
}

print("\n====================================")
print("       FINOPSFLOW PROJECT STATUS")
print("====================================")

print("\n1. PROJECT FILE CHECK")

for name, path in FILES.items():
    full_path = BASE_DIR / path

    if full_path.exists():
        print(f"PASS: {name}")
    else:
        print(f"NOT FOUND: {name}")

unified_file = BASE_DIR / "data/processed/unified_focus.parquet"

if unified_file.exists():

    print("\n2. UNIFIED BILLING DATA SUMMARY")

    data = pd.read_parquet(unified_file)

    print("Total Records:", len(data))
    print("Total Columns:", len(data.columns))

    print("\nProvider Distribution:")
    print(data["ProviderName"].value_counts())

    print("\nProvider-wise Billing Cost:")

    connection = duckdb.connect()

    connection.register("billing_data", data)

    result = connection.execute("""
        SELECT
            ProviderName,
            ROUND(SUM(BilledCost), 2) AS TotalCost
        FROM billing_data
        GROUP BY ProviderName
        ORDER BY TotalCost DESC
    """).fetchdf()

    print(result)

    print("\nService-wise Billing Cost:")

    result = connection.execute("""
        SELECT
            ServiceName,
            ROUND(SUM(BilledCost), 2) AS TotalCost
        FROM billing_data
        GROUP BY ServiceName
        ORDER BY TotalCost DESC
    """).fetchdf()

    print(result)

    connection.close()

else:
    print("\nUnified dataset is missing.")

benchmark_file = BASE_DIR / "data/processed/large_billing_data.parquet"

if benchmark_file.exists():

    print("\n3. LARGE DATASET SUMMARY")

    benchmark_data = pd.read_parquet(
        benchmark_file,
        columns=["ProviderName", "BilledCost"]
    )

    print("Benchmark Records:", len(benchmark_data))
    print(
        "Benchmark Total Cost:",
        round(benchmark_data["BilledCost"].sum(), 2)
    )

print("\n====================================")
print("       PROJECT STATUS CHECKED")
print("====================================")
