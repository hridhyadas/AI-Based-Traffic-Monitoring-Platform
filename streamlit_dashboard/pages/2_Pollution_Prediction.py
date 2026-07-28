import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from pollution_prediction.predict import predict_aqi

st.set_page_config(
    page_title="Pollution Prediction",
    page_icon="🌫",
    layout="wide"
) 

st.title("🌫 Pollution Prediction")
st.caption("Predict Air Quality Index (AQI)")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    pm25 = st.number_input(
        "PM2.5",
        value=50.0
    )

    pm10 = st.number_input(
        "PM10",
        value=80.0
    )

    no2 = st.number_input(
        "NO2",
        value=20.0
    )

    so2 = st.number_input(
        "SO2",
        value=10.0
    )

with col2:

    co = st.number_input(
        "CO",
        value=1.0
    )

    o3 = st.number_input(
        "O3",
        value=30.0
    )

    temperature = st.number_input(
        "Temperature",
        value=30.0
    )

    humidity = st.number_input(
        "Humidity",
        value=60.0
    )

st.markdown("---")

if st.button("Predict AQI"):

    aqi = predict_aqi(
        pm25,
        pm10,
        no2,
        so2,
        co,
        o3,
        temperature,
        humidity
    )

    st.metric(
        "Predicted AQI",
        round(aqi, 2)
    )

    if aqi <= 50:
        st.success("AQI Category : Good 🟢")

    elif aqi <= 100:
        st.info("AQI Category : Moderate 🟡")

    elif aqi <= 150:
        st.warning(
            "AQI Category : Unhealthy for Sensitive Groups 🟠"
        )

    elif aqi <= 200:
        st.warning(
            "AQI Category : Unhealthy 🔴"
        )

    elif aqi <= 300:
        st.error(
            "AQI Category : Very Unhealthy 🟣"
        )

    else:
        st.error(
            "AQI Category : Hazardous ⚫"
        )