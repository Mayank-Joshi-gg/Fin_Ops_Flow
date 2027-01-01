import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "unified_focus.parquet"

DETAIL_FILE = BASE_DIR / "data" / "analytics" / "business_unit_allocation.csv"

SUMMARY_FILE = BASE_DIR / "data" / "analytics" / "business_unit_cost_summary.csv"

business_units = [
    "Engineering",
    "Marketing",
    "Finance",
    "Operations"
]

# Read unified billing data
data = pd.read_parquet(INPUT_FILE)

# Create a unique key for each resource
data["ResourceKey"] = (
    data["ProviderName"].astype(str)
    + "_"
    + data["ResourceId"].astype(str)
)

# Assign each resource to a business unit
resources = sorted(data["ResourceKey"].unique())

resource_mapping = {
    resource: business_units[index % len(business_units)]
    for index, resource in enumerate(resources)
}

data["BusinessUnit"] = data["ResourceKey"].map(resource_mapping)

# Calculate total cloud cost
total_cost = data["BilledCost"].sum()

# Calculate business unit costs
summary = data.groupby("BusinessUnit").agg(
    TotalCloudCost=("BilledCost", "sum"),
    TotalResources=("ResourceId", "nunique")
).reset_index()

# Calculate percentage of total spending
if total_cost != 0:
    summary["CostPercentage"] = (
        summary["TotalCloudCost"] / total_cost
    ) * 100
else:
    summary["CostPercentage"] = 0

summary = summary.sort_values(
    by="TotalCloudCost",
    ascending=False
)

# Calculate provider-wise business unit costs
provider_summary = data.pivot_table(
    index="BusinessUnit",
    columns="ProviderName",
    values="BilledCost",
    aggfunc="sum",
    fill_value=0
).reset_index()

# Save detailed allocation
data.to_csv(DETAIL_FILE, index=False)

# Save summary
summary.to_csv(SUMMARY_FILE, index=False)

print("\nFINOPSFLOW - BUSINESS UNIT COST ALLOCATION")

print("\nTotal Cloud Cost:", round(total_cost, 2))

print("\nBusiness Unit Cost Summary:")

print(summary.round(2).to_string(index=False))

print("\nProvider-wise Cost Distribution:")

print(provider_summary.round(2).to_string(index=False))

print("\nOutput Files:")
print(DETAIL_FILE)
print(SUMMARY_FILE)

print("\nDay 24 Completed!")