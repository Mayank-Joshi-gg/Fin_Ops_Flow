import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "analytics" / "business_unit_allocation.csv"

OUTPUT_DIR = BASE_DIR / "data" / "analytics" / "charts"

OUTPUT_FILE = OUTPUT_DIR / "cloud_cost_sankey.html"

# Read allocation data
data = pd.read_csv(INPUT_FILE)

data["BilledCost"] = pd.to_numeric(
    data["BilledCost"], errors="coerce"
)

data = data.dropna(subset=["BilledCost", "ProviderName", "BusinessUnit"])

# Calculate provider to business unit costs
flow_data = data.groupby(
    ["ProviderName", "BusinessUnit"]
)["BilledCost"].sum().reset_index()

business_units = [
    "Engineering",
    "Marketing",
    "Finance",
    "Operations"
]

providers = ["AWS", "Azure"]

nodes = providers + business_units + ["Total Allocated Cost"]

node_indices = {
    name: index for index, name in enumerate(nodes)
}

source = []
target = []
value = []

# Provider to business unit flow
for _, row in flow_data.iterrows():

    source.append(node_indices[row["ProviderName"]])
    target.append(node_indices[row["BusinessUnit"]])
    value.append(float(row["BilledCost"]))

# Business unit to total cost flow
for unit in business_units:

    unit_cost = data.loc[
        data["BusinessUnit"] == unit,
        "BilledCost"
    ].sum()

    source.append(node_indices[unit])
    target.append(node_indices["Total Allocated Cost"])
    value.append(float(unit_cost))

# Create Sankey diagram
fig = go.Figure(
    data=[
        go.Sankey(
            node=dict(
                pad=25,
                thickness=22,
                line=dict(color="black", width=0.5),
                label=nodes
            ),
            link=dict(
                source=source,
                target=target,
                value=value
            )
        )
    ]
)

fig.update_layout(
    title_text="FinOpsFlow - Cloud Cost Distribution",
    font_size=13,
    height=650
)

# Save interactive chart
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

fig.write_html(str(OUTPUT_FILE))

print("\nFINOPSFLOW - CLOUD COST SANKEY DIAGRAM")

print("\nTotal Cloud Cost:", round(data["BilledCost"].sum(), 2))

print("\nCloud Provider Costs:")

print(
    data.groupby("ProviderName")["BilledCost"]
    .sum().round(2)
)

print("\nBusiness Unit Costs:")

print(
    data.groupby("BusinessUnit")["BilledCost"]
    .sum().round(2)
)

print("\nSankey diagram generated successfully!")

print("\nOutput File:")
print(OUTPUT_FILE)

print("\nDay 25 Completed!")