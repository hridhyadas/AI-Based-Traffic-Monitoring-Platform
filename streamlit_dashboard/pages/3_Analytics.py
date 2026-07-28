import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Traffic Analytics",
    layout="wide"
)

st.title("📊 Traffic Analytics")

try:

    df = pd.read_csv(
        "datasets/traffic_logs/traffic_log.csv"
    )

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Vehicles",
            int(df["Vehicle Count"].max())
        )

    with col2:
        st.metric(
            "Average Density",
            round(
                df["Density"].mean(),
                2
            )
        )

    with col3:
        st.metric(
            "Current Traffic",
            latest["Congestion"]
        )

    st.markdown("---")

    st.subheader("Vehicle Count Trend")

    st.line_chart(
        df["Vehicle Count"]
    )

    st.markdown("---")

    st.subheader("Density Trend")

    st.line_chart(
        df["Density"]
    )

    st.markdown("---")

    st.subheader("Traffic Logs")

    st.dataframe(
        df,
        use_container_width=True
    )

except FileNotFoundError:

    st.warning(
        "No analytics data available."
    )