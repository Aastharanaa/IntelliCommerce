import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import load_data
from components.cards import metric_card


st.set_page_config(
    page_title="Marketing Analytics",
    page_icon="📢",
    layout="wide"
)


st.title("📢 Marketing Analytics")

st.subheader(
    "Customer Engagement, Segmentation & Growth Insights"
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


# Remove customers without ID

customer_df = df.dropna(
    subset=["customer_id"]
)



# -------------------------
# CUSTOMER MARKETING METRICS
# -------------------------

customer_analysis = (
    customer_df
    .groupby("customer_id")
    .agg(
        {
            "revenue":"sum",
            "invoice":"nunique",
            "country":"first"
        }
    )
    .reset_index()
)


customer_analysis.columns = [
    "customer_id",
    "revenue",
    "orders",
    "country"
]



total_customers = (
    customer_analysis["customer_id"]
    .nunique()
)


repeat_customers = (
    customer_analysis[
        customer_analysis["orders"] > 1
    ]
    .shape[0]
)


high_value_customers = (
    customer_analysis[
        customer_analysis["revenue"] >
        customer_analysis["revenue"]
        .quantile(0.90)
    ]
    .shape[0]
)


avg_customer_revenue = (
    customer_analysis["revenue"]
    .mean()
)



# -------------------------
# KPI CARDS
# -------------------------

col1,col2,col3,col4 = st.columns(4)


with col1:

    metric_card(
        "👥 Customers",
        f"{total_customers:,}"
    )


with col2:

    metric_card(
        "🔁 Repeat Customers",
        f"{repeat_customers:,}"
    )


with col3:

    metric_card(
        "⭐ High Value Customers",
        f"{high_value_customers:,}"
    )


with col4:

    metric_card(
        "💰 Avg Customer Revenue",
        f"${avg_customer_revenue:,.0f}"
    )



st.markdown("---")



# -------------------------
# CUSTOMER SEGMENTATION
# -------------------------

st.subheader(
    "🎯 Customer Value Segmentation"
)



def segment(row):

    if row["revenue"] >= customer_analysis["revenue"].quantile(.90):
        return "Premium"

    elif row["revenue"] >= customer_analysis["revenue"].median():
        return "Regular"

    else:
        return "Low Value"



customer_analysis["segment"] = (
    customer_analysis
    .apply(
        segment,
        axis=1
    )
)



segment_data = (
    customer_analysis
    ["segment"]
    .value_counts()
    .reset_index()
)


segment_data.columns = [
    "segment",
    "customers"
]



fig = px.pie(
    segment_data,
    names="segment",
    values="customers",
    title="Customer Segments"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# -------------------------
# COUNTRY PERFORMANCE
# -------------------------

st.subheader(
    "🌍 Market Performance"
)


country_marketing = (
    customer_analysis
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
    country_marketing,
    x="country",
    y="revenue",
    title="Revenue Contribution by Market"
)



st.plotly_chart(
    fig2,
    use_container_width=True
)



# -------------------------
# MARKETING INSIGHTS
# -------------------------

st.subheader(
    "🤖 Marketing Recommendations"
)


top_market = (
    country_marketing
    .iloc[0]["country"]
)


st.success(
    f"Focus retention campaigns on customers from {top_market}."
)


st.info(
    "Premium customers should receive loyalty programs and personalized offers."
)


st.warning(
    "Low-value customer segments require targeted engagement campaigns."
)