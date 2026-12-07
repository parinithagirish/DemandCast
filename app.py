import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="DemandCast | AI Intelligence",
    page_icon="📊",
    layout="wide"
)

DATA = "data"

@st.cache_data
def load_data():
    return {
        "inventory": pd.read_csv(f"{DATA}/inventory_recommendations.csv"),
        "predictions": pd.read_csv(f"{DATA}/probabilistic_predictions.csv"),
        "comparison": pd.read_csv(f"{DATA}/model_comparison.csv")
    }

data = load_data()
inventory = data["inventory"]
predictions = data["predictions"]
comparison = data["comparison"]

st.markdown("""
<style>
.stApp {background-color: #0b1120; color: #f1f5f9;}
[data-testid="stSidebar"] {background-color: #111c31;}
.metric-card {
    background: #17243b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #293b58;
}
h1, h2, h3 {color: #e2e8f0;}
</style>
""", unsafe_allow_html=True)

st.title("📊 DemandCast")
st.caption("AI-powered demand forecasting & inventory intelligence")

st.divider()

# SIDEBAR
st.sidebar.title("Control Center")

stores = ["All"] + sorted(inventory["store_id"].unique().tolist())
selected_store = st.sidebar.selectbox("Select Store", stores)

items = ["All"] + sorted(inventory["item_id"].unique().tolist())
selected_item = st.sidebar.selectbox("Select Product", items)

filtered = inventory.copy()

if selected_store != "All":
    filtered = filtered[filtered["store_id"] == selected_store]

if selected_item != "All":
    filtered = filtered[filtered["item_id"] == selected_item]

# KPI SECTION
total_products = len(filtered)
reorder_count = (filtered["stock_status"] == "REORDER NOW").sum()
total_order = filtered["recommended_order"].sum()
avg_demand = filtered["avg_daily_demand"].mean()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Products Monitored", f"{total_products:,}")
c2.metric("Products to Reorder", f"{reorder_count:,}")
c3.metric("Recommended Units", f"{total_order:,.0f}")
c4.metric("Average Daily Demand", f"{avg_demand:.1f}")

st.divider()

# INVENTORY INTELLIGENCE
st.subheader("📦 Inventory Intelligence")

left, right = st.columns(2)

with left:
    status_counts = filtered["stock_status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Products"]

    fig = px.pie(
        status_counts,
        names="Status",
        values="Products",
        hole=0.55,
        title="Inventory Health"
    )
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        filtered.sort_values("recommended_order", ascending=False).head(10),
        x="item_id",
        y="recommended_order",
        color="stock_status",
        title="Top 10 Recommended Restocking Quantities"
    )
    fig.update_layout(template="plotly_dark", xaxis_title="Product")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Restocking Recommendations")

st.dataframe(
    filtered.sort_values("recommended_order", ascending=False),
    use_container_width=True,
    hide_index=True
)

st.divider()

# FORECASTING
st.subheader("🔮 Demand Forecasting")

forecast_view = predictions.copy()

if selected_store != "All":
    forecast_view = forecast_view[
        forecast_view["store_id"] == selected_store
    ]

if selected_item != "All":
    forecast_view = forecast_view[
        forecast_view["item_id"] == selected_item
    ]

if not forecast_view.empty:
    forecast_view["date"] = pd.to_datetime(forecast_view["date"])

    series = forecast_view.groupby("date").agg(
        Actual=("sales", "sum"),
        Predicted=("predicted_sales", "sum"),
        Lower=("lower_80", "sum"),
        Upper=("upper_80", "sum")
    ).reset_index()

    fig = px.line(
        series,
        x="date",
        y=["Actual", "Predicted", "Lower", "Upper"],
        title="Actual vs Predicted Demand with 80% Prediction Interval"
    )
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No forecast data available for this selection.")

st.divider()

# MODEL PERFORMANCE
st.subheader("🧠 Model Performance")

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True
)

# SHAP
st.subheader("🔍 AI Explainability")

shap_path = f"{DATA}/shap_summary.png"

if os.path.exists(shap_path):
    st.image(shap_path, caption="SHAP Feature Importance")
else:
    st.info("SHAP visualization not found.")

st.divider()

st.caption(
    "DemandCast | AI Demand Forecasting & Inventory Intelligence | Portfolio Project"
)