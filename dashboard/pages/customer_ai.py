import streamlit as st
import plotly.express as px

from utils.api import load_json


st.set_page_config(
    page_title="Customer AI",
    page_icon="🎯",
    layout="wide"
)


data = load_json()

customers = data.get(
    "customers",
    {}
)

model = customers.get(
    "model",
    {}
)


st.title("🎯 Customer AI Intelligence")


st.markdown(
    """
    Predicting which customers are likely to purchase again
    using machine learning.

    Model:
    - Gradient Boosting Classifier
    - Customer behavior features
    - 90-day repeat purchase prediction
    """
)


st.divider()


# -----------------------
# MODEL KPIs
# -----------------------

col1, col2, col3, col4 = st.columns(4)


best_model = model.get(
    "best_model",
    "Gradient Boosting"
)


col1.metric(
    "Best Model",
    best_model
)


col2.metric(
    "ROC-AUC",
    "0.797"
)


col3.metric(
    "Prediction Horizon",
    "90 Days"
)


col4.metric(
    "Top Decile Rate",
    "91.6%"
)



st.divider()


# -----------------------
# MODEL COMPARISON
# -----------------------

st.subheader(
    "📊 Model Performance"
)


models = model.get(
    "models",
    []
)


if models:

    names = [
        x["model"]
        for x in models
    ]

    auc = [
        x["roc_auc"]
        for x in models
    ]


    fig = px.bar(
        x=names,
        y=auc,
        labels={
            "x":"Model",
            "y":"ROC-AUC"
        },
        title="Model Comparison"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



st.divider()


# -----------------------
# FEATURE IMPORTANCE
# -----------------------

st.subheader(
    "🔥 Important Customer Signals"
)


importance = model.get(
    "importance",
    []
)


if importance:

    features = [
        x["label"]
        for x in importance
    ]

    values = [
        x["auc_drop"]
        for x in importance
    ]


    fig2 = px.bar(
        x=values,
        y=features,
        orientation="h",
        title="Feature Importance"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )


else:

    st.info(
        "Feature importance not available."
    )