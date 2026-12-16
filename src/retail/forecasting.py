import streamlit as st
import plotly.graph_objects as go

from dashboard.utils.api import load_json


st.set_page_config(
    page_title="AI Forecasting",
    page_icon="🔮",
    layout="wide"
)


data = load_json()

forecast = data["forecast"]


st.title("🔮 AI Demand Forecasting")


# -----------------------
# KPI CARDS
# -----------------------

col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "Products Forecasted",
    forecast["products"]
)


col2.metric(
    "Forecast Weeks",
    forecast["test_weeks"]
)


col3.metric(
    "Best Model",
    "Gradient Boosting"
)


col4.metric(
    "WAPE Improvement",
    f"{forecast['wape_reduction_vs_best_baseline']}%"
)



st.divider()


# -----------------------
# MODEL PERFORMANCE
# -----------------------

st.subheader("📊 Model Accuracy Comparison")


accuracy = forecast["accuracy"]


models = []
wapes = []


for item in accuracy:

    models.append(
        item["model"]
    )

    wapes.append(
        item["wape"]
    )


fig = go.Figure(
    data=[
        go.Bar(
            x=models,
            y=wapes,
            text=wapes,
            textposition="auto"
        )
    ]
)


fig.update_layout(
    xaxis_title="Model",
    yaxis_title="WAPE (Lower is Better)",
    height=400
)


st.plotly_chart(
    fig,
    use_container_width=True
)



st.divider()


# -----------------------
# FORECAST EXAMPLE
# -----------------------

st.subheader("📈 Actual vs Forecast")


examples = forecast["examples"]


product_names = [
    x["description"]
    for x in examples
]


selected = st.selectbox(
    "Select Product",
    product_names
)


product = next(
    x for x in examples
    if x["description"] == selected
)



fig2 = go.Figure()


fig2.add_trace(
    go.Scatter(
        x=product["weeks"],
        y=product["units"],
        mode="lines",
        name="Actual Demand"
    )
)


fig2.add_trace(
    go.Scatter(
        x=product["weeks"][-len(product["forecast"]):],
        y=product["forecast"],
        mode="lines",
        name="Forecast"
    )
)


fig2.update_layout(
    height=500,
    xaxis_title="Week",
    yaxis_title="Units"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



st.success(
    "Forecasting model uses Gradient Boosting with lag features, seasonality and backtesting."
)