import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BILLING_FILE = BASE_DIR / "data/processed/unified_focus.parquet"
DAU_FILE = BASE_DIR / "data/analytics/dau_data.csv"
OUTPUT_FILE = BASE_DIR / "data/analytics/unit_economics.csv"

if not BILLING_FILE.exists():
    raise FileNotFoundError("Unified billing data not found.")

if not DAU_FILE.exists():
    raise FileNotFoundError("DAU data not found. Complete Day 16 first.")

billing = pd.read_parquet(BILLING_FILE)
dau = pd.read_csv(DAU_FILE)

billing["ChargePeriodStart"] = pd.to_datetime(
    billing["ChargePeriodStart"]
).dt.date

dau["Date"] = pd.to_datetime(dau["Date"]).dt.date

daily_cost = billing.groupby(
    "ChargePeriodStart"
)["BilledCost"].sum().reset_index()

daily_cost.columns = ["Date", "DailyCloudCost"]

result = pd.merge(
    daily_cost,
    dau,
    on="Date",
    how="inner"
)

result["CostPerActiveUser"] = (
    result["DailyCloudCost"] / result["ActiveUsers"]
)

result["CostPerActiveUser"] = result[
    "CostPerActiveUser"
].round(4)

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

result.to_csv(OUTPUT_FILE, index=False)

print("\nFINOPSFLOW - UNIT ECONOMICS ANALYSIS")

print("\nDaily Cost per Active User:")
print(result.head(10))

print("\nTotal matched days:", len(result))

print(
    "Average daily cloud cost:",
    round(result["DailyCloudCost"].mean(), 2)
)

print(
    "Average daily active users:",
    round(result["ActiveUsers"].mean(), 2)
)

print(
    "Average cost per active user:",
    round(result["CostPerActiveUser"].mean(), 4)
)

print(
    "Highest cost per active user:",
    round(result["CostPerActiveUser"].max(), 4)
)

print(
    "Lowest cost per active user:",
    round(result["CostPerActiveUser"].min(), 4)
)

print("\nSaved at:", OUTPUT_FILE)