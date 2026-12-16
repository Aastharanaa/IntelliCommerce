import streamlit as st
from utils.api import load_data, load_json
from components.cards import metric_card
from components.charts import line_chart, bar_chart


st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------
# LOAD DATA
# -------------------------

df = load_data()
pipeline = load_json()

# -------------------------
# SIDEBAR FILTERS
# -------------------------

st.sidebar.header("🔍 Dashboard Filters")

countries = sorted(df["country"].dropna().unique())

selected_country = st.sidebar.selectbox(
    "Country",
    ["All"] + countries
)

if selected_country != "All":
    df = df[df["country"] == selected_country]

# -------------------------
# TITLE
# -------------------------

st.title("📊 IntelliCommerce Executive Dashboard")

st.markdown(
    """
    ### AI-Powered Retail Analytics & Decision Intelligence Platform
    """
)

st.markdown("---")

# -------------------------
# METRICS
# -------------------------

df["revenue"] = df["quantity"] * df["price"]

total_revenue = df["revenue"].sum()
total_orders = df["invoice"].nunique()
total_customers = df["customer_id"].nunique()
total_products = df["description"].nunique()

c1, c2, c3, c4 = st.columns(4)

with c1:
    metric_card(
        "💰 Revenue",
        f"${total_revenue:,.0f}"
    )

with c2:
    metric_card(
        "📦 Orders",
        f"{total_orders:,}"
    )

with c3:
    metric_card(
        "👥 Customers",
        f"{total_customers:,}"
    )

with c4:
    metric_card(
        "🛒 Products",
        f"{total_products:,}"
    )

st.markdown("---")

# -------------------------
# MONTHLY SALES
# -------------------------

df["month"] = (
    df["invoice_ts"]
    .dt.to_period("M")
    .astype(str)
)

monthly_sales = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
)

# -------------------------
# TOP PRODUCTS
# -------------------------

top_products = (
    df.groupby("description")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

left, right = st.columns(2)

with left:

    fig = line_chart(
        monthly_sales,
        "month",
        "revenue",
        "📈 Monthly Revenue Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig2 = bar_chart(
        top_products,
        "description",
        "revenue",
        "🏆 Top Products by Revenue"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.markdown("---")

# -------------------------
# AI INSIGHTS
# -------------------------

st.subheader("🤖 AI Model Summary")

forecast = pipeline.get("forecast", {})
customers = pipeline.get("customers", {})
recommender = pipeline.get("recommender", {})

a1, a2, a3 = st.columns(3)

with a1:

    st.metric(
        "Forecast Models",
        len(
            forecast.get("accuracy", [])
        )
    )

with a2:

    st.metric(
        "Customer Segments",
        len(
            customers.get("segments", [])
        )
    )

with a3:

    st.metric(
        "Recommendation Models",
        len(
            recommender.get("models", [])
        )
    )

st.markdown("---")

# -------------------------
# DATA QUALITY
# -------------------------

quality = pipeline.get("quality", {})

q1, q2, q3 = st.columns(3)

with q1:

    st.info(
        f"✅ Quality Checks Passed: {quality.get('checks_passed', 'N/A')}"
    )

with q2:

    st.success(
        f"📈 Revenue Share Forecasted: {forecast.get('revenue_share', 'N/A')}"
    )

with q3:

    st.warning(
        f"📦 Forecast Products: {forecast.get('products', 'N/A')}"
    )

st.markdown("---")

# -------------------------
# BUSINESS SUMMARY
# -------------------------

st.subheader("📋 Executive Summary")

st.markdown(
    f"""
- **Total Revenue:** **${total_revenue:,.0f}**
- **Total Orders:** **{total_orders:,}**
- **Active Customers:** **{total_customers:,}**
- **Products Sold:** **{total_products:,}**
- **Forecasting Models Evaluated:** **{len(forecast.get('accuracy', []))}**
- **Customer Segments:** **{len(customers.get('segments', []))}**
- **Recommendation Models:** **{len(recommender.get('models', []))}**
"""
)