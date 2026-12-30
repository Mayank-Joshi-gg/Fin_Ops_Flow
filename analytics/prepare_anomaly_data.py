import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "unified_focus.parquet"

OUTPUT_FILE = BASE_DIR / "data" / "analytics" / "resource_daily_cost.csv"

print("\nFINOPSFLOW - ANOMALY DATA PREPARATION\n")

billing = pd.read_parquet(INPUT_FILE)

billing["ChargePeriodStart"] = pd.to_datetime(
    billing["ChargePeriodStart"]
)

billing["Date"] = billing["ChargePeriodStart"].dt.date

billing["BilledCost"] = pd.to_numeric(
    billing["BilledCost"],
    errors="coerce"
)

billing = billing.dropna(
    subset=["Date", "ResourceId", "BilledCost"]
)

resource_data = (
    billing.groupby(
        ["Date", "ProviderName", "ServiceName", "ResourceId"],
        as_index=False
    )["BilledCost"]
    .sum()
)

resource_data = resource_data.sort_values(
    ["ResourceId", "Date"]
)

resource_data["AverageCost"] = (
    resource_data.groupby("ResourceId")["BilledCost"]
    .transform("mean")
)

resource_data["CostDifference"] = (
    resource_data["BilledCost"] - resource_data["AverageCost"]
)

resource_data["CostChangePercent"] = (
    resource_data.groupby("ResourceId")["BilledCost"]
    .pct_change()
    .fillna(0) * 100
)

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

resource_data.to_csv(
    OUTPUT_FILE,
    index=False
)

print("Resource-level billing data prepared successfully!")

print("\nTotal Records:", len(resource_data))

print("\nUnique Resources:", resource_data["ResourceId"].nunique())

print("\nAverage Daily Cost:", round(resource_data["BilledCost"].mean(), 2))

print("\nOutput File:", OUTPUT_FILE)

print("\nSample Data:")

print(resource_data.head(10))

print("\nDay 20 Completed!")