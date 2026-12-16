import streamlit as st


def metric_card(title, value, delta=None):

    html = f"""
    <div style="
        background:linear-gradient(135deg,#2563eb,#1e40af);
        color:white;
        padding:22px;
        border-radius:18px;
        box-shadow:0 8px 20px rgba(0,0,0,.18);
        margin-bottom:18px;
    ">

        <div style="
            font-size:15px;
            opacity:.9;
        ">
            {title}
        </div>

        <div style="
            font-size:34px;
            font-weight:700;
            margin-top:10px;
        ">
            {value}
        </div>

    """

    if delta is not None:

        html += f"""
        <div style="
            margin-top:8px;
            color:#d1fae5;
            font-size:14px;
        ">
            ▲ {delta}
        </div>
        """

    html += "</div>"

    st.markdown(
        html,
        unsafe_allow_html=True
    )