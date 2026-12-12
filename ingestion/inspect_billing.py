import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

aws_file = BASE_DIR / "data/raw/aws/aws_billing.csv"
azure_file = BASE_DIR / "data/raw/azure/azure_billing.csv"

aws_data = pd.read_csv(aws_file)
azure_data = pd.read_csv(azure_file)


def inspect_data(name, data):
    print("\n" + "=" * 50)
    print(name, "BILLING DATA")
    print("=" * 50)

    print("\nTotal Records:", len(data))

    print("\nColumn Names:")
    for column in data.columns:
        print("-", column)

    print("\nData Types:")
    print(data.dtypes)

    print("\nMissing Values:")
    print(data.isnull().sum())

    print("\nFirst Five Records:")
    print(data.head())


inspect_data("AWS", aws_data)
inspect_data("AZURE", azure_data)

print("\nBilling data inspection completed!")