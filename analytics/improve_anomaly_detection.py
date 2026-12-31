import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "analytics" / "resource_history.csv"
OUTPUT_FILE = BASE_DIR / "data" / "analytics" / "improved_anomalies.csv"
SCORED_FILE = BASE_DIR / "data" / "analytics" / "resource_cost_analysis.csv"

data = pd.read_csv(INPUT_FILE)

data["BilledCost"] = pd.to_numeric(data["BilledCost"], errors="coerce")
data = data.dropna(subset=["ResourceId", "BilledCost"])

# Calculate median cost for each resource
data["MedianCost"] = data.groupby("ResourceId")["BilledCost"].transform("median")

# Calculate absolute deviation
data["AbsoluteDeviation"] = abs(data["BilledCost"] - data["MedianCost"])

# Calculate MAD
data["MAD"] = data.groupby("ResourceId")["AbsoluteDeviation"].transform("median")

# Calculate standard deviation
data["StdDev"] = data.groupby("ResourceId")["BilledCost"].transform("std")

# Handle zero MAD values
data["MAD"] = data["MAD"].replace(0, np.nan)
data["MAD"] = data["MAD"].fillna(data["StdDev"] / 1.4826)
data["MAD"] = data["MAD"].fillna(0.000001)

# Calculate Modified Z-Score
data["ModifiedZScore"] = (
    0.6745 * (data["BilledCost"] - data["MedianCost"]) / data["MAD"]
)

# Calculate cost increase percentage
data["CostIncreasePercent"] = (
    (data["BilledCost"] - data["MedianCost"])
    / data["MedianCost"].replace(0, np.nan)
) * 100

# Detect unusual cost increases
data["AnomalyStatus"] = np.where(
    data["ModifiedZScore"] > 3.5,
    "Anomaly",
    "Normal"
)

# Save complete analysis
data.to_csv(SCORED_FILE, index=False)

# Save only anomalies
anomalies = data[data["AnomalyStatus"] == "Anomaly"].copy()

anomalies = anomalies.sort_values(
    by="ModifiedZScore",
    ascending=False
)

anomalies.to_csv(OUTPUT_FILE, index=False)

print("\nFINOPSFLOW - IMPROVED ANOMALY DETECTION")

print("\nTotal Records Analysed:", len(data))
print("Unique Resources:", data["ResourceId"].nunique())
print("Normal Records:", (data["AnomalyStatus"] == "Normal").sum())
print("Anomalies Detected:", len(anomalies))

print("\nTop Detected Anomalies:")

print(
    anomalies[
        [
            "Date",
            "ProviderName",
            "ResourceId",
            "BilledCost",
            "MedianCost",
            "CostIncreasePercent",
            "ModifiedZScore"
        ]
    ].head(10).round(2)
)

print("\nOutput Files:")
print(OUTPUT_FILE)
print(SCORED_FILE)

print("\nDay 22 Completed!")