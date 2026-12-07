import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="DemandCast | AI Intelligence",
    page_icon="📈",
    layout="wide"
)

DATA = "data"

@st.cache_data
def load_data():
    inventory = pd.read_csv(f"{DATA}/inventory_recommendations.csv")
    comparison = pd.read_csv(f"{DATA}/model_comparison.csv")
    forecast = pd.read_csv(f"{DATA}/forecast_summary.csv")
    return inventory, comparison, forecast

inventory, comparison, forecast = load_data()

st.markdown("""
<style>
.stApp {background-color: #0b1220; color: #f1f5f9;}
[data-testid="stMetric"] {
    background: #172337;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263750;
}
</style>
""", unsafe_allow_html=True)

st.title("📈 DemandCast")
st.caption("AI-Powered Demand Forecasting & Inventory Intelligence")

st.divider()

# KPI metrics
total_products = len(inventory)
total_orders = int(inventory["recommended_order"].sum())
low_stock = int(inventory["stock_status"].astype(str).str.contains(
    "low|reorder|out", case=False
).sum())

c1, c2, c3 = st.columns(3)
c1.metric("Products Monitored", f"{total_products:,}")
c2.metric("Recommended Units to Order", f"{total_orders:,}")
c3.metric("Products Requiring Attention", f"{low_stock:,}")

st.divider()

# Forecast
st.subheader("📊 Demand Forecast")

forecast["date"] = pd.to_datetime(forecast["date"])

fig = px.line(
    forecast,
    x="date",
    y=["Actual", "Predicted", "Lower", "Upper"],
    labels={"value": "Units Sold", "date": "Date", "variable": "Series"},
    template="plotly_dark"
)
fig.update_layout(
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220",
    legend_title="Forecast"
)
st.plotly_chart(fig, use_container_width=True)

st.caption("The shaded-range equivalent is represented by the lower and upper 80% prediction bounds.")

st.divider()

# Inventory
st.subheader("📦 Inventory Intelligence")

if "stock_status" in inventory.columns:
    status_counts = inventory["stock_status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Products"]

    left, right = st.columns(2)

    with left:
        fig = px.pie(
            status_counts,
            names="Status",
            values="Products",
            hole=0.55,
            template="plotly_dark"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("#### Inventory Recommendations")
        st.dataframe(
            inventory.sort_values("recommended_order", ascending=False),
            use_container_width=True,
            hide_index=True
        )

st.divider()

# Model comparison
st.subheader("🤖 Model Performance Comparison")

st.dataframe(comparison, use_container_width=True, hide_index=True)

best_model = comparison.sort_values("WMAPE (%)").iloc[0]

st.success(
    f"Best performing model: {best_model['Model']} "
    f"— WMAPE: {best_model['WMAPE (%)']:.2f}%"
)

st.divider()

st.caption(
    "DemandCast | AI Forecasting & Inventory Decision Support | "
    "Academic Portfolio Project"
)
