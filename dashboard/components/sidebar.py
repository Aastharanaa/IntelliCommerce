import streamlit as st


def create_sidebar():

    st.sidebar.title("🚀 IntelliCommerce")

    st.sidebar.caption(
        "AI-Powered Retail Analytics"
    )

    st.sidebar.markdown("---")

    # ==========================
    # BUSINESS DASHBOARDS
    # ==========================

    st.sidebar.markdown("## 📊 Business Dashboards")

    st.sidebar.page_link(
        "pages/executive.py",
        label="Executive Dashboard",
        icon="📈"
    )

    st.sidebar.page_link(
        "pages/sales.py",
        label="Sales Analytics",
        icon="💰"
    )

    st.sidebar.page_link(
        "pages/customers.py",
        label="Customer Analytics",
        icon="👥"
    )

    st.sidebar.page_link(
        "pages/inventory.py",
        label="Inventory",
        icon="📦"
    )

    st.sidebar.page_link(
        "pages/suppliers.py",
        label="Suppliers",
        icon="🚚"
    )

    st.sidebar.page_link(
        "pages/marketing.py",
        label="Marketing",
        icon="📢"
    )

    st.sidebar.page_link(
        "pages/profit.py",
        label="Profit",
        icon="💵"
    )

    st.sidebar.markdown("---")

    # ==========================
    # AI MODULES
    # ==========================

    st.sidebar.markdown("## 🤖 AI Intelligence")

    st.sidebar.page_link(
        "pages/forecasting_ai.py",
        label="Demand Forecasting",
        icon="🔮"
    )

    st.sidebar.page_link(
        "pages/customer_ai.py",
        label="Customer Prediction",
        icon="🎯"
    )

    st.sidebar.page_link(
        "pages/recommendations.py",
        label="Recommendation Engine",
        icon="🛒"
    )

    st.sidebar.markdown("---")

    # ==========================
    # SETTINGS
    # ==========================

    st.sidebar.markdown("## ⚙ System")

    st.sidebar.page_link(
        "pages/settings.py",
        label="Settings",
        icon="⚙️"
    )

    st.sidebar.markdown("---")

    st.sidebar.success("🟢 System Ready")

    st.sidebar.caption("IntelliCommerce v1.0")