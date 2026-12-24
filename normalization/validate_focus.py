import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

aws_file = BASE_DIR / "data/processed/aws/aws_focus.parquet"
azure_file = BASE_DIR / "data/processed/azure/azure_focus.parquet"
unified_file = BASE_DIR / "data/processed/unified_focus.parquet"

aws_source = BASE_DIR / "data/processed/aws_quality_checked.csv"
azure_source = BASE_DIR / "data/processed/azure_quality_checked.csv"

expected_columns = [
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd",
    "ProviderName",
    "PublisherName",
    "ServiceName",
    "ServiceCategory",
    "ResourceId",
    "BillingCurrency",
    "BilledCost",
    "EffectiveCost",
    "ChargeCategory"
]

required_columns = [
    "ProviderName",
    "ServiceName",
    "ResourceId",
    "BillingCurrency",
    "BilledCost",
    "EffectiveCost"
]


def check_result(name, condition):
    if condition:
        print(f"PASS: {name}")
    else:
        print(f"FAIL: {name}")


def load_data(file_path):
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_parquet(file_path)


def validate_dataset(name, data):
    print(f"\n--- {name} Validation ---")

    check_result(
        "Correct FOCUS-style columns",
        list(data.columns) == expected_columns
    )

    check_result(
        "Required fields have no missing values",
        not data[required_columns].isnull().any().any()
    )

    check_result(
        "BilledCost contains valid numeric values",
        pd.to_numeric(data["BilledCost"], errors="coerce").notnull().all()
    )

    check_result(
        "EffectiveCost contains valid numeric values",
        pd.to_numeric(data["EffectiveCost"], errors="coerce").notnull().all()
    )

    check_result(
        "Costs are non-negative in this synthetic dataset",
        (data["BilledCost"] >= 0).all()
        and (data["EffectiveCost"] >= 0).all()
    )

    print("Total records:", len(data))
    print("Total BilledCost:", round(data["BilledCost"].sum(), 2))
    print("Total EffectiveCost:", round(data["EffectiveCost"].sum(), 2))

    print("\nProvider distribution:")
    print(data["ProviderName"].value_counts())

    print("\nService category distribution:")
    print(data["ServiceCategory"].value_counts())


def compare_cost(name, focus_data, source_file):
    source = pd.read_csv(source_file)

    original_total = pd.to_numeric(
        source["Cost"], errors="coerce"
    ).sum()

    normalized_total = focus_data["BilledCost"].sum()

    check_result(
        f"{name} cost total preserved",
        np.isclose(original_total, normalized_total, atol=0.01)
    )

    print("Original cost total:", round(original_total, 2))
    print("Normalized cost total:", round(normalized_total, 2))


def main():
    print("FINOPSFLOW - FOCUS DATA VALIDATION")

    aws = load_data(aws_file)
    azure = load_data(azure_file)
    unified = load_data(unified_file)

    validate_dataset("AWS", aws)
    validate_dataset("AZURE", azure)
    validate_dataset("UNIFIED", unified)

    print("\n--- Record Count Checks ---")

    check_result("AWS has 1000 records", len(aws) == 1000)
    check_result("Azure has 1000 records", len(azure) == 1000)
    check_result("Unified data has 2000 records", len(unified) == 2000)

    print("\n--- Schema Checks ---")

    check_result(
        "AWS and Azure have the same columns",
        list(aws.columns) == list(azure.columns)
    )

    check_result(
        "Unified data has the expected columns",
        list(unified.columns) == expected_columns
    )

    print("\n--- Cost Preservation Checks ---")

    compare_cost("AWS", aws, aws_source)
    compare_cost("Azure", azure, azure_source)

    original_combined = aws["BilledCost"].sum() + azure["BilledCost"].sum()

    check_result(
        "Unified cost total matches AWS + Azure",
        np.isclose(
            unified["BilledCost"].sum(),
            original_combined,
            atol=0.01
        )
    )

    print("\n--- Final Summary ---")
    print("AWS records:", len(aws))
    print("Azure records:", len(azure))
    print("Unified records:", len(unified))
    print("Unified BilledCost:", round(unified["BilledCost"].sum(), 2))

    print("\nValidation process completed.")


if __name__ == "__main__":
    main()
