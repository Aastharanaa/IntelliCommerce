import streamlit as st
import plotly.graph_objects as go
from utils.api import load_json

st.set_page_config(
    page_title="AI Forecasting",
    page_icon="🔮",
    layout="wide"
)


# Load pipeline output
data = load_json()

forecast = data.get("forecast", {})


st.title("🔮 AI Demand Forecasting")

st.markdown(
    """
    Machine learning based demand forecasting using:
    - Gradient Boosting
    - Lag features
    - Seasonality
    - Historical demand patterns
    - Backtesting evaluation
    """
)


# -----------------------------
# KPI SECTION
# -----------------------------

col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "Products Forecasted",
    forecast.get("products", "N/A")
)


col2.metric(
    "Test Weeks",
    forecast.get("test_weeks", "N/A")
)


col3.metric(
    "Best Model",
    "Gradient Boosting"
)


col4.metric(
    "WAPE Improvement",
    str(
        forecast.get(
            "wape_reduction_vs_best_baseline",
            "N/A"
        )
    )
)



st.divider()


# -----------------------------
# MODEL ACCURACY
# -----------------------------

st.subheader("📊 Forecast Model Comparison")


accuracy = forecast.get(
    "accuracy",
    []
)


if accuracy:

    models = [
        x["model"]
        for x in accuracy
    ]

    wapes = [
        x["wape"]
        for x in accuracy
    ]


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
        height=400,
        yaxis_title="WAPE (Lower is Better)",
        xaxis_title="Model"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



st.divider()



# -----------------------------
# PRODUCT FORECAST
# -----------------------------

st.divider()

st.subheader("📈 Product Level Demand Forecast")


examples = forecast.get("examples", [])


if len(examples) > 0:

    product_names = [
        item["description"]
        for item in examples
    ]


    selected_product = st.selectbox(
        "Choose a product",
        product_names
    )


    selected_data = next(
        item
        for item in examples
        if item["description"] == selected_product
    )


    col1, col2, col3 = st.columns(3)


    col1.metric(
        "Stock Code",
        selected_data["stock_code"]
    )


    col2.metric(
        "Forecast WAPE",
        selected_data["wape"]
    )


    col3.metric(
        "Baseline WAPE",
        selected_data["baseline_wape"]
    )


    fig2 = go.Figure()


    fig2.add_trace(
        go.Scatter(
            x=selected_data["weeks"],
            y=selected_data["units"],
            mode="lines",
            name="Actual Demand"
        )
    )


    fig2.add_trace(
        go.Scatter(
            x=selected_data["weeks"][-len(selected_data["forecast"]):],
            y=selected_data["forecast"],
            mode="lines",
            name="AI Forecast"
        )
    )


    fig2.add_trace(
        go.Scatter(
            x=selected_data["weeks"][-len(selected_data["baseline"]):],
            y=selected_data["baseline"],
            mode="lines",
            name="Baseline"
        )
    )


    fig2.update_layout(
        height=500,
        title=selected_product,
        xaxis_title="Week",
        yaxis_title="Units Sold"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )


else:

    st.warning(
        "Forecast examples are not available."
    )