import pandas as pd
import json
import urllib.request
import urllib.error
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "analytics" / "improved_anomalies.csv"

OUTPUT_FILE = BASE_DIR / "data" / "analytics" / "cost_alerts.json"

# Add your webhook URL here when available
WEBHOOK_URL = "https://webhook.site/51e7c367-cb6f-4cfb-a7e8-a35438ffcf07"

data = pd.read_csv(INPUT_FILE)

alerts = []

for _, row in data.iterrows():

    alert = {
        "alert_type": "Cloud Cost Anomaly",
        "date": str(row["Date"]),
        "provider": str(row["ProviderName"]),
        "resource_id": str(row["ResourceId"]),
        "billed_cost": round(float(row["BilledCost"]), 2),
        "normal_cost": round(float(row["MedianCost"]), 2),
        "cost_increase_percent": round(
            float(row["CostIncreasePercent"]), 2
        ),
        "modified_z_score": round(
            float(row["ModifiedZScore"]), 2
        ),
        "status": "High Cost Alert"
    }

    alerts.append(alert)

# Create final alert report
report = {
    "project": "FinOpsFlow",
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "total_anomalies": len(alerts),
    "alerts": alerts
}

# Save alerts as JSON
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("\nFINOPSFLOW - AUTOMATED COST ALERT SYSTEM")

print("\nTotal Anomalies:", len(alerts))

print("\nGenerated Alerts:")

for alert in alerts[:5]:
    print("\nResource:", alert["resource_id"])
    print("Provider:", alert["provider"])
    print("Actual Cost:", alert["billed_cost"])
    print("Normal Cost:", alert["normal_cost"])
    print("Cost Increase:", alert["cost_increase_percent"], "%")

# Send alerts through webhook if configured
if WEBHOOK_URL:

    try:
        request = urllib.request.Request(
            WEBHOOK_URL,
            data=json.dumps(report).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=15) as response:
            print("\nWebhook Response:", response.status)
            print("Alerts sent successfully!")

    except (urllib.error.URLError, TimeoutError) as error:
        print("\nWebhook sending failed:", error)

else:
    print("\nWebhook URL not configured.")
    print("Alerts have been generated and saved locally.")

print("\nAlert File:", OUTPUT_FILE)

print("\nDay 23 Completed!")