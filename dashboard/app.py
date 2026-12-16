import streamlit as st
from pathlib import Path
from components.sidebar import create_sidebar


st.set_page_config(
    page_title="IntelliCommerce",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------------------------------
# LOAD CUSTOM CSS
# ---------------------------------------

css_file = Path("dashboard/static/style.css")

if css_file.exists():
    with open(css_file) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


# ---------------------------------------
# SIDEBAR
# ---------------------------------------

create_sidebar()

st.sidebar.markdown("---")

st.sidebar.info(
    """
Dataset

• 1.06M Transactions

• 5,900 Customers

• 4,000 Products

Machine Learning Ready
"""
)

# ---------------------------------------
# HEADER
# ---------------------------------------

st.title("🚀 IntelliCommerce")

st.markdown(
    """
### AI-Powered Retail Analytics & Decision Intelligence Platform

An end-to-end retail analytics platform combining **Business Intelligence,
Machine Learning, Forecasting, Customer Analytics, and Recommendation Systems**
to help organizations make data-driven decisions.
"""
)

st.markdown("---")


# ---------------------------------------
# PLATFORM OVERVIEW
# ---------------------------------------

left, right = st.columns([2, 1])


with left:

    st.subheader("📈 Platform Features")

    st.markdown("""
- 📊 Executive Dashboard
- 💰 Sales Analytics
- 👥 Customer Analytics
- 📦 Inventory Intelligence
- 🚚 Supplier Analytics
- 📢 Marketing Analytics
- 💵 Profit Analysis

### 🤖 AI Modules

- 🔮 Demand Forecasting
- 🎯 Customer Prediction
- 🛒 Recommendation Engine
""")


with right:

    st.subheader("📌 Technology Stack")

    st.info("""
**Frontend**
- Streamlit
- Plotly

**Backend**
- Python
- DuckDB
- Pandas

**Machine Learning**
- Scikit-Learn
- Gradient Boosting

**Data Engineering**
- ETL Pipeline
- Feature Engineering
""")


st.markdown("---")


# ---------------------------------------
# PROJECT METRICS
# ---------------------------------------

st.subheader("📊 Project Highlights")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Transactions",
    "1.06M+"
)

c2.metric(
    "Customers",
    "5.9K+"
)

c3.metric(
    "Products",
    "4K+"
)

c4.metric(
    "AI Modules",
    "3"
)

st.markdown("---")


# ---------------------------------------
# QUICK START
# ---------------------------------------

st.subheader("🚀 Quick Navigation")

col1, col2, col3 = st.columns(3)

with col1:

    st.success(
        """
📊 Business Dashboards

Executive

Sales

Customers

Inventory

Suppliers

Marketing

Profit
"""
    )

with col2:

    st.success(
        """
🤖 AI Intelligence

Demand Forecasting

Customer Prediction

Recommendation Engine
"""
    )

with col3:

    st.success(
        """
⚙ Utilities

Settings

Dashboard Filters

Export Reports
"""
    )


st.markdown("---")


st.info(
    "👈 Select a module from the left sidebar to explore IntelliCommerce."
)