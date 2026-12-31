
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.ensemble import IsolationForest

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "analytics" / "resource_daily_cost.csv"

HISTORY_FILE = BASE_DIR / "data" / "analytics" / "resource_history.csv"

OUTPUT_FILE = BASE_DIR / "data" / "analytics" / "detected_anomalies.csv"

print("\nFINOPSFLOW - CLOUD COST ANOMALY DETECTION\n")

# Load existing billing data
billing = pd.read_csv(INPUT_FILE)

# Generate historical records for each resource
history = []

for _, resource in billing.iterrows():

    base_cost = resource["BilledCost"]

    for day in range(1, 31):

        cost = base_cost * np.random.uniform(0.90, 1.10)

        history.append({
            "Date": pd.Timestamp("2026-11-01") + pd.Timedelta(days=day - 1),
            "ProviderName": resource["ProviderName"],
            "ServiceName": resource["ServiceName"],
            "ResourceId": resource["ResourceId"],
            "BilledCost": round(cost, 2)
        })

# Create historical dataset
history_df = pd.DataFrame(history)

# Add controlled cost spikes to selected resources
spike_resources = history_df["ResourceId"].unique()[:20]

for resource_id in spike_resources:

    mask = (
        (history_df["ResourceId"] == resource_id) &
        (history_df["Date"] == pd.Timestamp("2026-11-30"))
    )

    history_df.loc[mask, "BilledCost"] *= 4

# Save historical dataset
HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

history_df.to_csv(HISTORY_FILE, index=False)

print("Historical resource data generated!")
print("Total Records:", len(history_df))
print("Unique Resources:", history_df["ResourceId"].nunique())

# Prepare machine learning data
history_df["LogCost"] = np.log1p(history_df["BilledCost"])

model = IsolationForest(
    n_estimators=100,
    contamination=0.01,
    random_state=42
)

history_df["Prediction"] = model.fit_predict(
    history_df[["LogCost"]]
)

# Convert predictions into readable labels
history_df["AnomalyStatus"] = history_df["Prediction"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Select detected anomalies
anomalies = history_df[
    history_df["AnomalyStatus"] == "Anomaly"
].copy()

# Save results
anomalies.to_csv(OUTPUT_FILE, index=False)

print("\nANOMALY DETECTION RESULTS")

print("Total Records Analysed:", len(history_df))
print("Anomalies Detected:", len(anomalies))

print("\nSample Detected Anomalies:")

print(
    anomalies[
        ["Date", "ProviderName", "ResourceId", "BilledCost", "AnomalyStatus"]
    ].head(20)
)

print("\nOutput Files:")
print(HISTORY_FILE)
print(OUTPUT_FILE)

print("\nDay 21 Completed!")
