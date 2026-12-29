import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data/processed/unified_focus.parquet"
OUTPUT_FILE = BASE_DIR / "data/processed/large_billing_data.parquet"

if not INPUT_FILE.exists():
    raise FileNotFoundError("Unified FOCUS dataset not found. Complete previous steps first.")

data = pd.read_parquet(INPUT_FILE)

target_records = 100000

large_data = pd.concat(
    [data] * (target_records // len(data) + 1),
    ignore_index=True
).head(target_records).copy()

np.random.seed(42)

large_data["BilledCost"] = (
    large_data["BilledCost"] *
    np.random.uniform(0.9, 1.1, target_records)
).round(2)

large_data["EffectiveCost"] = large_data["BilledCost"]

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

large_data.to_parquet(
    OUTPUT_FILE,
    engine="pyarrow",
    compression="snappy",
    index=False
)

print("Large dataset generated successfully.")
print("Original records:", len(data))
print("Generated records:", len(large_data))
print("Total BilledCost:", round(large_data["BilledCost"].sum(), 2))
print("Output file:", OUTPUT_FILE)