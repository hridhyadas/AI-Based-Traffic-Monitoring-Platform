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
    page_title="Database",
    layout="wide"
)

st.title("🗂 Traffic Database")

try:

    df = pd.read_csv(
        "datasets/traffic_logs/traffic_log.csv"
    )

    st.success(
        f"{len(df)} Records Found"
    )

    st.dataframe(
        df,
        use_container_width=True
    )

except FileNotFoundError:

    st.warning(
        "Database file not found."
    )