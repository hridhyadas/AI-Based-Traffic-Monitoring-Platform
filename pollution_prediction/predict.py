import joblib
import pandas as pd

model = joblib.load("models/aqi_model.pkl")
scaler = joblib.load("models/aqi_scaler.pkl")


def predict_aqi(
    pm25,
    pm10,
    no2,
    so2,
    co,
    o3,
    temperature,
    humidity
):

    data = pd.DataFrame(
        [[
            pm25,
            pm10,
            no2,
            so2,
            co,
            o3,
            temperature,
            humidity
        ]],
        columns=[
            "pm25",
            "pm10",
            "no2",
            "so2",
            "co",
            "o3",
            "temperature",
            "humidity"
        ]
    )

    data_scaled = scaler.transform(data)

    prediction = model.predict(data_scaled)

    return round(float(prediction[0]), 2)