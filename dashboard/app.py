
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="FinOpsFlow Dashboard",
    page_icon="☁️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

BILLING_FILE = BASE_DIR / "data" / "processed" / "unified_focus.parquet"
UNIT_FILE = BASE_DIR / "data" / "analytics" / "unit_economics.csv"

st.title("☁️ FinOpsFlow")
st.subheader("Cloud Cost Intelligence & Unit Economics Dashboard")

if not BILLING_FILE.exists() or not UNIT_FILE.exists():
    st.error("Required data files are missing. Please check your data folders.")
    st.stop()

billing = pd.read_parquet(BILLING_FILE)
unit = pd.read_csv(UNIT_FILE)

billing["ChargePeriodStart"] = pd.to_datetime(billing["ChargePeriodStart"])
unit["Date"] = pd.to_datetime(unit["Date"])

st.sidebar.header("Dashboard Filters")

providers = ["All"] + sorted(billing["ProviderName"].dropna().unique().tolist())

selected_provider = st.sidebar.selectbox(
    "Select Cloud Provider",
    providers
)

filtered_billing = billing.copy()

if selected_provider != "All":
    filtered_billing = filtered_billing[
        filtered_billing["ProviderName"] == selected_provider
    ]

total_cost = filtered_billing["BilledCost"].sum()

aws_cost = billing.loc[
    billing["ProviderName"] == "AWS", "BilledCost"
].sum()

azure_cost = billing.loc[
    billing["ProviderName"] == "Azure", "BilledCost"
].sum()

average_users = unit["ActiveUsers"].mean()
average_cost_per_user = unit["CostPerActiveUser"].mean()

st.header("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Cloud Cost", f"${total_cost:,.2f}")
col2.metric("AWS Cost", f"${aws_cost:,.2f}")
col3.metric("Azure Cost", f"${azure_cost:,.2f}")
col4.metric("Average Active Users", f"{average_users:,.0f}")

st.divider()

st.header("Cloud Provider Cost Comparison")

provider_data = (
    filtered_billing.groupby("ProviderName", as_index=False)["BilledCost"]
    .sum()
)

fig1 = px.bar(
    provider_data,
    x="ProviderName",
    y="BilledCost",
    color="ProviderName",
    title="Total Cost by Cloud Provider"
)

st.plotly_chart(fig1, use_container_width=True)

st.header("Daily Cloud Spending")

daily_cost = (
    filtered_billing.groupby("ChargePeriodStart", as_index=False)["BilledCost"]
    .sum()
)

fig2 = px.line(
    daily_cost,
    x="ChargePeriodStart",
    y="BilledCost",
    markers=True,
    title="Daily Cloud Cost"
)

st.plotly_chart(fig2, use_container_width=True)

st.header("Unit Economics")

col5, col6 = st.columns(2)

col5.metric(
    "Average Cost Per Active User",
    f"${average_cost_per_user:.4f}"
)

fig3 = px.line(
    unit,
    x="Date",
    y="ActiveUsers",
    markers=True,
    title="Daily Active Users"
)

st.plotly_chart(fig3, use_container_width=True)

fig4 = px.line(
    unit,
    x="Date",
    y="CostPerActiveUser",
    markers=True,
    title="Cloud Cost Per Active User"
)

st.plotly_chart(fig4, use_container_width=True)

st.header("Billing Data Preview")

st.dataframe(filtered_billing.head(20), use_container_width=True)

st.success("FinOpsFlow Dashboard Loaded Successfully!")
