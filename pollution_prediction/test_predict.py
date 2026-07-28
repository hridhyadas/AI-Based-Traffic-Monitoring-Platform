from predict import predict_aqi

aqi = predict_aqi(
    50,
    80,
    20,
    10,
    1,
    30,
    30,
    60
)

print("Predicted AQI:", aqi)