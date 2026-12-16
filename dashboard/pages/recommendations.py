import streamlit as st
import plotly.express as px

from utils.api import load_json

st.set_page_config(
    page_title="Recommendation Engine",
    page_icon="🛒",
    layout="wide"
)

data = load_json()

recommender = data.get("recommender", {})

st.title("🛒 AI Product Recommendation Engine")

st.markdown("""
Frequently Bought Together recommendations using
Item-to-Item Collaborative Filtering.
""")

st.divider()

# ---------------- KPI ----------------

models = recommender.get("models", [])

if models:

    model = models[0]
    baseline = models[1]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Hit Rate @10",
        round(model["hit_rate_at_10"] * 100, 1)
    )

    c2.metric(
        "Hit Rate @5",
        round(model["hit_rate_at_5"] * 100, 1)
    )

    c3.metric(
        "MRR",
        round(model["mean_reciprocal_rank"], 3)
    )

    c4.metric(
        "Lift",
        recommender.get("lift_at_10")
    )

st.divider()

# ---------------- MODEL COMPARISON ----------------

st.subheader("📊 Recommendation Performance")

if models:

    fig = px.bar(
        x=[m["model"] for m in models],
        y=[m["hit_rate_at_10"] for m in models],
        labels={
            "x": "Model",
            "y": "Hit Rate @10"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- PRODUCT SELECTOR ----------------

examples = recommender.get("examples", [])

if examples:

    selected = st.selectbox(
        "Select Product",
        [e["description"] for e in examples]
    )

    product = next(
        e for e in examples
        if e["description"] == selected
    )

    st.subheader("Frequently Bought Together")

    rows = []

    for n in product["neighbours"]:

        rows.append({
            "Product": n["description"],
            "Similarity": n["similarity"],
            "Orders Together": n["orders_together"]
        })

    st.dataframe(
        rows,
        use_container_width=True
    )

else:

    st.warning("No recommendation examples available.")