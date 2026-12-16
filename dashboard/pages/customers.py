import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import load_data
from components.cards import metric_card


st.set_page_config(
    page_title="Customer Analytics",
    page_icon="👥",
    layout="wide"
)


st.title("👥 Customer Analytics")

st.subheader(
    "Customer Behavior, Segmentation & Value Analysis"
)


st.markdown("---")


# -------------------------
# LOAD DATA
# -------------------------

df = load_data()


# Revenue calculation

df["revenue"] = (
    df["quantity"] *
    df["price"]
)


# Remove missing customers

customer_df = df.dropna(
    subset=["customer_id"]
)



# -------------------------
# KPI METRICS
# -------------------------

total_customers = (
    customer_df["customer_id"]
    .nunique()
)


total_revenue = (
    customer_df["revenue"]
    .sum()
)


avg_customer_value = (
    total_revenue /
    total_customers
)


repeat_customers = (
    customer_df
    .groupby("customer_id")
    ["invoice"]
    .nunique()
)


repeat_count = (
    repeat_customers[
        repeat_customers > 1
    ]
    .count()
)



col1,col2,col3,col4 = st.columns(4)


with col1:
    metric_card(
        "👥 Customers",
        f"{total_customers:,}"
    )


with col2:
    metric_card(
        "💰 Revenue",
        f"${total_revenue:,.0f}"
    )


with col3:
    metric_card(
        "⭐ Avg Customer Value",
        f"${avg_customer_value:,.2f}"
    )


with col4:
    metric_card(
        "🔁 Repeat Customers",
        f"{repeat_count:,}"
    )



st.markdown("---")



# -------------------------
# TOP CUSTOMERS
# -------------------------


st.subheader(
    "🏆 Top Customers"
)


top_customers = (
    customer_df
    .groupby("customer_id")
    ["revenue"]
    .sum()
    .sort_values(
        ascending=False
    )
    .head(10)
    .reset_index()
)


fig = px.bar(
    top_customers,
    x="customer_id",
    y="revenue",
    title="Top 10 Customers by Revenue"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# -------------------------
# COUNTRY ANALYSIS
# -------------------------


st.subheader(
    "🌍 Customer Distribution by Country"
)


country_data = (
    customer_df
    .groupby("country")
    ["customer_id"]
    .nunique()
    .sort_values(
        ascending=False
    )
    .head(15)
    .reset_index()
)


fig2 = px.bar(
    country_data,
    x="country",
    y="customer_id",
    title="Customers by Country"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



# -------------------------
# RFM SEGMENTATION
# -------------------------


st.subheader(
    "🎯 Customer Segmentation (RFM)"
)


rfm = customer_df.groupby(
    "customer_id"
).agg(
    {
        "invoice_ts":"max",
        "invoice":"nunique",
        "revenue":"sum"
    }
)


rfm.columns = [
    "last_purchase",
    "frequency",
    "monetary"
]


rfm["recency"] = (
    pd.Timestamp.now()
    -
    rfm["last_purchase"]
).dt.days



st.dataframe(
    rfm.head(20)
)