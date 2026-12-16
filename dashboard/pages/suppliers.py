import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import load_data
from components.cards import metric_card


st.set_page_config(
    page_title="Supplier Analytics",
    page_icon="🚚",
    layout="wide"
)


st.title("🚚 Supplier Analytics")

st.subheader(
    "Supplier Contribution, Dependency & Supply Chain Risk"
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



# -------------------------
# SUPPLIER PROXY ANALYSIS
# -------------------------
# Dataset does not contain supplier information.
# Country is used as supplier region proxy.


supplier_data = (
    df.groupby("country")
    .agg(
        {
            "revenue":"sum",
            "quantity":"sum",
            "description":"nunique",
            "invoice":"nunique"
        }
    )
    .reset_index()
)


supplier_data.columns = [
    "supplier_region",
    "revenue",
    "units",
    "products",
    "orders"
]



# -------------------------
# KPI SECTION
# -------------------------

total_regions = (
    supplier_data["supplier_region"]
    .nunique()
)


total_products = (
    supplier_data["products"]
    .sum()
)


top_supplier = (
    supplier_data
    .sort_values(
        "revenue",
        ascending=False
    )
    .iloc[0]["supplier_region"]
)


avg_region_revenue = (
    supplier_data["revenue"]
    .mean()
)



col1,col2,col3,col4 = st.columns(4)


with col1:
    metric_card(
        "🌍 Supplier Regions",
        f"{total_regions}"
    )


with col2:
    metric_card(
        "📦 Products Covered",
        f"{total_products:,}"
    )


with col3:
    metric_card(
        "🏆 Top Region",
        top_supplier
    )


with col4:
    metric_card(
        "💰 Avg Revenue",
        f"${avg_region_revenue:,.0f}"
    )



st.markdown("---")



# -------------------------
# SUPPLIER CONTRIBUTION
# -------------------------

st.subheader(
    "💰 Revenue Contribution by Supplier Region"
)


fig = px.bar(
    supplier_data
    .sort_values(
        "revenue",
        ascending=False
    )
    .head(15),
    x="supplier_region",
    y="revenue",
    title="Supplier Region Revenue"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# -------------------------
# PRODUCT DEPENDENCY
# -------------------------

st.subheader(
    "📦 Product Dependency Analysis"
)


dependency = (
    supplier_data
    .sort_values(
        "products",
        ascending=False
    )
    .head(15)
)


fig2 = px.bar(
    dependency,
    x="supplier_region",
    y="products",
    title="Products Supplied by Region"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



# -------------------------
# RISK ANALYSIS
# -------------------------

st.subheader(
    "⚠️ Supplier Risk Analysis"
)


supplier_data["revenue_share"] = (
    supplier_data["revenue"]
    /
    supplier_data["revenue"].sum()
    *
    100
)


risk = supplier_data[
    supplier_data["revenue_share"] > 10
]


if len(risk) > 0:

    st.warning(
        "High dependency detected on these supplier regions:"
    )

    st.dataframe(
        risk[
            [
                "supplier_region",
                "revenue_share"
            ]
        ]
    )

else:

    st.success(
        "Supplier dependency is well distributed."
    )



# -------------------------
# SUPPLIER TABLE
# -------------------------

st.subheader(
    "📊 Supplier Performance Table"
)


st.dataframe(
    supplier_data
    .sort_values(
        "revenue",
        ascending=False
    )
)