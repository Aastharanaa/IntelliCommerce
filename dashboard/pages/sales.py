import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import load_data
from components.cards import metric_card


st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📈",
    layout="wide"
)


st.title("📈 Sales Analytics")

st.subheader(
    "Revenue Trends, Market Performance & Sales Intelligence"
)

st.markdown("---")


# -------------------------
# LOAD DATA
# -------------------------

df = load_data()


df["revenue"] = (
    df["quantity"] *
    df["price"]
)


df["invoice_ts"] = pd.to_datetime(
    df["invoice_ts"]
)



# -------------------------
# KPI METRICS
# -------------------------

total_revenue = df["revenue"].sum()

total_orders = (
    df["invoice"]
    .nunique()
)


average_order_value = (
    total_revenue /
    total_orders
)


total_units = (
    df["quantity"]
    .sum()
)



col1,col2,col3,col4 = st.columns(4)


with col1:
    metric_card(
        "💰 Total Revenue",
        f"${total_revenue:,.0f}"
    )


with col2:
    metric_card(
        "📦 Orders",
        f"{total_orders:,}"
    )


with col3:
    metric_card(
        "🧾 Average Order Value",
        f"${average_order_value:,.2f}"
    )


with col4:
    metric_card(
        "📦 Units Sold",
        f"{total_units:,}"
    )



st.markdown("---")



# -------------------------
# MONTHLY SALES TREND
# -------------------------

st.subheader(
    "📅 Monthly Revenue Trend"
)


monthly_sales = (
    df
    .groupby(
        df["invoice_ts"]
        .dt
        .to_period("M")
        .astype(str)
    )
    ["revenue"]
    .sum()
    .reset_index()
)


monthly_sales.columns = [
    "month",
    "revenue"
]


fig = px.line(
    monthly_sales,
    x="month",
    y="revenue",
    markers=True,
    title="Monthly Revenue Growth"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# -------------------------
# COUNTRY SALES
# -------------------------

st.subheader(
    "🌍 Sales by Country"
)


country_sales = (
    df
    .groupby("country")
    ["revenue"]
    .sum()
    .sort_values(
        ascending=False
    )
    .head(15)
    .reset_index()
)


fig2 = px.bar(
    country_sales,
    x="country",
    y="revenue",
    title="Top Countries by Revenue"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



# -------------------------
# DAILY SALES PATTERN
# -------------------------

st.subheader(
    "📆 Daily Sales Pattern"
)


daily_sales = (
    df
    .groupby(
        df["invoice_ts"]
        .dt
        .day_name()
    )
    ["revenue"]
    .sum()
    .reset_index()
)


daily_sales.columns = [
    "day",
    "revenue"
]


fig3 = px.bar(
    daily_sales,
    x="day",
    y="revenue",
    title="Revenue by Day"
)


st.plotly_chart(
    fig3,
    use_container_width=True
)



# -------------------------
# SALES INSIGHTS
# -------------------------

st.subheader(
    "🤖 Sales Insights"
)


best_country = (
    country_sales.iloc[0]["country"]
)


st.success(
    f"Highest revenue market: {best_country}"
)


st.info(
    "Monthly revenue trend can be used for demand forecasting."
)


st.warning(
    "Seasonality analysis can improve inventory planning."
)