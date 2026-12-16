import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import load_data
from components.cards import metric_card


st.set_page_config(
    page_title="Profit Analytics",
    page_icon="💰",
    layout="wide"
)


st.title("💰 Profit Analytics")

st.subheader(
    "Profitability, Margins & Business Performance"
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


# Estimated cost model

df["cost"] = (
    df["revenue"] * 0.70
)


df["profit"] = (
    df["revenue"]
    -
    df["cost"]
)


df["margin"] = (
    df["profit"]
    /
    df["revenue"]
    *
    100
)



# -------------------------
# KPI SECTION
# -------------------------

total_revenue = (
    df["revenue"]
    .sum()
)


total_profit = (
    df["profit"]
    .sum()
)


profit_margin = (
    total_profit /
    total_revenue *
    100
)


avg_profit = (
    df["profit"]
    .mean()
)



col1,col2,col3,col4 = st.columns(4)


with col1:

    metric_card(
        "💰 Revenue",
        f"${total_revenue:,.0f}"
    )


with col2:

    metric_card(
        "📈 Estimated Profit",
        f"${total_profit:,.0f}"
    )


with col3:

    metric_card(
        "📊 Margin",
        f"{profit_margin:.2f}%"
    )


with col4:

    metric_card(
        "💵 Avg Profit",
        f"${avg_profit:,.2f}"
    )



st.markdown("---")



# -------------------------
# PRODUCT PROFITABILITY
# -------------------------

st.subheader(
    "🏆 Most Profitable Products"
)



product_profit = (
    df
    .groupby("description")
    .agg(
        {
            "revenue":"sum",
            "profit":"sum"
        }
    )
    .sort_values(
        "profit",
        ascending=False
    )
    .head(10)
    .reset_index()
)



fig = px.bar(
    product_profit,
    x="description",
    y="profit",
    title="Top 10 Products by Profit"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# -------------------------
# COUNTRY PROFIT
# -------------------------

st.subheader(
    "🌍 Profit by Country"
)



country_profit = (
    df
    .groupby("country")
    ["profit"]
    .sum()
    .sort_values(
        ascending=False
    )
    .head(15)
    .reset_index()
)



fig2 = px.bar(
    country_profit,
    x="country",
    y="profit",
    title="Country Profit Contribution"
)



st.plotly_chart(
    fig2,
    use_container_width=True
)



# -------------------------
# PROFIT DISTRIBUTION
# -------------------------

st.subheader(
    "📊 Profit Distribution"
)



profit_category = pd.DataFrame(
    {
        "Category":[
            "Profit",
            "Cost"
        ],
        "Amount":[
            total_profit,
            total_revenue-total_profit
        ]
    }
)



fig3 = px.pie(
    profit_category,
    names="Category",
    values="Amount",
    title="Revenue Split"
)



st.plotly_chart(
    fig3,
    use_container_width=True
)



# -------------------------
# INSIGHTS
# -------------------------

st.subheader(
    "🤖 Profit Insights"
)


best_product = (
    product_profit
    .iloc[0]["description"]
)


best_country = (
    country_profit
    .iloc[0]["country"]
)


st.success(
    f"Most profitable product: {best_product}"
)


st.info(
    f"Highest profit market: {best_country}"
)


st.warning(
    "Replace estimated costs with supplier pricing for accurate margins."
)