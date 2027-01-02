
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BILLING_FILE = BASE_DIR / "data" / "processed" / "unified_focus.parquet"
UNIT_FILE = BASE_DIR / "data" / "analytics" / "unit_economics.csv"
BUSINESS_FILE = BASE_DIR / "data" / "analytics" / "business_unit_allocation.csv"
ANOMALY_FILE = BASE_DIR / "data" / "analytics" / "improved_anomalies.csv"

st.set_page_config(
    page_title="FinOpsFlow Dashboard",
    page_icon="💰",
    layout="wide"
)

st.title("FinOpsFlow - Cloud Cost Intelligence Dashboard")
st.caption("Cloud billing analytics, unit economics and anomaly detection")

required_files = [
    BILLING_FILE,
    UNIT_FILE,
    BUSINESS_FILE,
    ANOMALY_FILE
]

missing_files = [file for file in required_files if not file.exists()]

if missing_files:
    st.error("Some required project files are missing:")
    for file in missing_files:
        st.write(str(file))
    st.stop()

billing = pd.read_parquet(BILLING_FILE)
unit_data = pd.read_csv(UNIT_FILE)
business_data = pd.read_csv(BUSINESS_FILE)
anomalies = pd.read_csv(ANOMALY_FILE)

total_cost = billing["BilledCost"].sum()
aws_cost = billing.loc[
    billing["ProviderName"] == "AWS", "BilledCost"
].sum()
azure_cost = billing.loc[
    billing["ProviderName"] == "Azure", "BilledCost"
].sum()

average_users = unit_data["ActiveUsers"].mean()
average_unit_cost = unit_data["CostPerActiveUser"].mean()

st.header("Overall Cloud Cost")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Cloud Cost", f"${total_cost:,.2f}")
col2.metric("AWS Cost", f"${aws_cost:,.2f}")
col3.metric("Azure Cost", f"${azure_cost:,.2f}")
col4.metric("Average Active Users", f"{average_users:,.0f}")

st.divider()

st.header("Cloud Cost Analytics")

col1, col2 = st.columns(2)

with col1:
    provider_data = pd.DataFrame({
        "Provider": ["AWS", "Azure"],
        "Cost": [aws_cost, azure_cost]
    })

    fig = px.bar(
        provider_data,
        x="Provider",
        y="Cost",
        title="AWS vs Azure Cloud Cost",
        text_auto=".2s"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.line(
        unit_data,
        x="Date",
        y="DailyCloudCost",
        title="Daily Cloud Spending",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig = px.line(
        unit_data,
        x="Date",
        y="ActiveUsers",
        title="Daily Active Users",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:
    fig = px.line(
        unit_data,
        x="Date",
        y="CostPerActiveUser",
        title="Cost Per Active User",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("Business Unit Cost Allocation")

business_summary = business_data.groupby(
    "BusinessUnit"
).agg(
    TotalCloudCost=("BilledCost", "sum"),
    TotalResources=("ResourceId", "nunique")
).reset_index()

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        business_summary,
        x="BusinessUnit",
        y="TotalCloudCost",
        title="Cloud Cost by Business Unit",
        text_auto=".2s"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.pie(
        business_summary,
        names="BusinessUnit",
        values="TotalCloudCost",
        title="Business Unit Cost Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

st.subheader("Business Unit Cost Details")

st.dataframe(
    business_summary.round(2),
    use_container_width=True
)

st.divider()

st.header("Cloud Cost Sankey Diagram")

flow_data = business_data.groupby(
    ["ProviderName", "BusinessUnit"]
)["BilledCost"].sum().reset_index()

providers = ["AWS", "Azure"]
units = business_summary["BusinessUnit"].tolist()
nodes = providers + units + ["Total Cloud Cost"]

node_map = {
    name: index for index, name in enumerate(nodes)
}

sources = []
targets = []
values = []

for _, row in flow_data.iterrows():
    sources.append(node_map[row["ProviderName"]])
    targets.append(node_map[row["BusinessUnit"]])
    values.append(float(row["BilledCost"]))

for unit in units:
    cost = business_summary.loc[
        business_summary["BusinessUnit"] == unit,
        "TotalCloudCost"
    ].iloc[0]

    sources.append(node_map[unit])
    targets.append(node_map["Total Cloud Cost"])
    values.append(float(cost))

sankey = go.Figure(
    data=[
        go.Sankey(
            node=dict(
                pad=20,
                thickness=20,
                label=nodes
            ),
            link=dict(
                source=sources,
                target=targets,
                value=values
            )
        )
    ]
)

sankey.update_layout(
    title="Cloud Provider to Business Unit Cost Flow",
    height=550
)

st.plotly_chart(sankey, use_container_width=True)

st.divider()

st.header("Cloud Cost Anomaly Detection")

st.metric(
    "Total Detected Anomalies",
    len(anomalies)
)

if len(anomalies) > 0:
    st.warning("Unusual cloud spending patterns detected.")

    display_columns = [
        "Date",
        "ProviderName",
        "ResourceId",
        "BilledCost",
        "MedianCost",
        "CostIncreasePercent",
        "ModifiedZScore"
    ]

    st.dataframe(
        anomalies[display_columns].round(2),
        use_container_width=True
    )
else:
    st.success("No anomalies detected.")

st.divider()

st.header("Billing Data Preview")

st.dataframe(
    billing.head(20),
    use_container_width=True
)

st.success("FinOpsFlow Dashboard Loaded Successfully!")
