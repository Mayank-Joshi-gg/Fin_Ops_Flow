import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

UNIT_FILE = BASE_DIR / "data/analytics/unit_economics.csv"
BILLING_FILE = BASE_DIR / "data/processed/unified_focus.parquet"

OUTPUT_DIR = BASE_DIR / "data/analytics/charts"

if not UNIT_FILE.exists():
    raise FileNotFoundError(
        "Unit economics file not found. Complete Day 17 first."
    )

if not BILLING_FILE.exists():
    raise FileNotFoundError("Unified billing data not found.")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

data = pd.read_csv(UNIT_FILE)
billing = pd.read_parquet(BILLING_FILE)

data["Date"] = pd.to_datetime(data["Date"])

billing["ChargePeriodStart"] = pd.to_datetime(
    billing["ChargePeriodStart"]
)

print("\nFINOPSFLOW - DATA VISUALIZATION")

# Chart 1: Daily Cloud Cost

fig1 = px.line(
    data,
    x="Date",
    y="DailyCloudCost",
    title="Daily Cloud Spending",
    markers=True,
    labels={
        "Date": "Date",
        "DailyCloudCost": "Cloud Cost"
    }
)

fig1.write_html(OUTPUT_DIR / "daily_cloud_cost.html")

# Chart 2: Daily Active Users

fig2 = px.bar(
    data,
    x="Date",
    y="ActiveUsers",
    title="Daily Active Users",
    labels={
        "Date": "Date",
        "ActiveUsers": "Active Users"
    }
)

fig2.write_html(OUTPUT_DIR / "daily_active_users.html")

# Chart 3: Cost per Active User

fig3 = px.line(
    data,
    x="Date",
    y="CostPerActiveUser",
    title="Cost per Active User",
    markers=True,
    labels={
        "Date": "Date",
        "CostPerActiveUser": "Cost per User"
    }
)

fig3.write_html(OUTPUT_DIR / "cost_per_active_user.html")

# Chart 4: AWS vs Azure Cost

provider_cost = billing.groupby(
    "ProviderName"
)["BilledCost"].sum().reset_index()

fig4 = px.bar(
    provider_cost,
    x="ProviderName",
    y="BilledCost",
    title="AWS vs Azure Cloud Cost",
    labels={
        "ProviderName": "Cloud Provider",
        "BilledCost": "Total Cost"
    }
)

fig4.write_html(OUTPUT_DIR / "provider_cost_comparison.html")

print("\nAll charts generated successfully!")

print("\nGenerated Files:")

for file in OUTPUT_DIR.iterdir():
    print(file.name)

print("\nCharts saved inside:", OUTPUT_DIR)