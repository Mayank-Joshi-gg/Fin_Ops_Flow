import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data/processed/unified_focus.parquet"
OUTPUT_FILE = BASE_DIR / "data/analytics/dau_data.csv"

if not INPUT_FILE.exists():
    raise FileNotFoundError("Unified FOCUS dataset not found.")

billing_data = pd.read_parquet(INPUT_FILE)

dates = pd.to_datetime(
    billing_data["ChargePeriodStart"]
).dt.date.unique()

dates = sorted(dates)

np.random.seed(42)

dau_data = pd.DataFrame({
    "Date": dates,
    "ActiveUsers": np.random.randint(400, 1200, len(dates))
})

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

dau_data.to_csv(OUTPUT_FILE, index=False)

print("\nDAU DATA GENERATED SUCCESSFULLY")

print("\nTotal Days:", len(dau_data))
print("Average Daily Active Users:", round(dau_data["ActiveUsers"].mean()))
print("Maximum Active Users:", dau_data["ActiveUsers"].max())
print("Minimum Active Users:", dau_data["ActiveUsers"].min())

print("\nSample DAU Data:")
print(dau_data.head(10))

print("\nSaved at:", OUTPUT_FILE)