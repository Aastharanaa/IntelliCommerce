import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import load_data
from components.cards import metric_card


st.set_page_config(
    page_title="Inventory Analytics",
    page_icon="📦",
    layout="wide"
)


st.title("📦 Inventory Analytics")

st.subheader(
    "Product Performance, Stock Intelligence & ABC Analysis"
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


# -------------------------
# PRODUCT LEVEL DATA
# -------------------------

product_data = (
    df.groupby("description")
    .agg(
        {
            "quantity":"sum",
            "revenue":"sum",
            "invoice":"nunique"
        }
    )
    .reset_index()
)


product_data.columns = [
    "product",
    "units_sold",
    "revenue",
    "orders"
]


# -------------------------
# KPI SECTION
# -------------------------

total_products = (
    product_data["product"]
    .nunique()
)


total_units = (
    product_data["units_sold"]
    .sum()
)


top_product = (
    product_data
    .sort_values(
        "revenue",
        ascending=False
    )
    .iloc[0]["product"]
)


avg_revenue = (
    product_data["revenue"]
    .mean()
)



col1,col2,col3,col4 = st.columns(4)


with col1:
    metric_card(
        "🛒 Products",
        f"{total_products:,}"
    )


with col2:
    metric_card(
        "📦 Units Sold",
        f"{total_units:,}"
    )


with col3:
    metric_card(
        "🏆 Best Product",
        top_product[:20]
    )


with col4:
    metric_card(
        "💰 Avg Product Revenue",
        f"${avg_revenue:,.0f}"
    )



st.markdown("---")



# -------------------------
# TOP SELLING PRODUCTS
# -------------------------


st.subheader(
    "🔥 Top Products by Revenue"
)


top_products = (
    product_data
    .sort_values(
        "revenue",
        ascending=False
    )
    .head(10)
)


fig = px.bar(
    top_products,
    x="product",
    y="revenue",
    title="Top 10 Products"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# -------------------------
# SLOW MOVING PRODUCTS
# -------------------------


st.subheader(
    "🐢 Slow Moving Products"
)


slow_products = (
    product_data
    .sort_values(
        "units_sold"
    )
    .head(10)
)


fig2 = px.bar(
    slow_products,
    x="product",
    y="units_sold",
    title="Products With Lowest Sales"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



# -------------------------
# ABC ANALYSIS
# -------------------------


st.subheader(
    "📊 ABC Inventory Classification"
)


abc = product_data.sort_values(
    "revenue",
    ascending=False
)


abc["revenue_percentage"] = (
    abc["revenue"]
    /
    abc["revenue"].sum()
    *
    100
)


abc["cumulative_percentage"] = (
    abc["revenue_percentage"]
    .cumsum()
)


def classify(value):

    if value <= 80:
        return "A"

    elif value <= 95:
        return "B"

    else:
        return "C"



abc["category"] = (
    abc["cumulative_percentage"]
    .apply(classify)
)



st.dataframe(
    abc.head(50)
)



# Category distribution

category_count = (
    abc["category"]
    .value_counts()
    .reset_index()
)


category_count.columns = [
    "Category",
    "Products"
]


fig3 = px.pie(
    category_count,
    names="Category",
    values="Products",
    title="ABC Category Distribution"
)


st.plotly_chart(
    fig3,
    use_container_width=True
)