import joblib

from sklearn.ensemble import RandomForestRegressor

from preprocess import preprocess_data


X_train, X_test, y_train, y_test, scaler = preprocess_data(
    "datasets/pollution/pollution.csv"
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

joblib.dump(
    model,
    "models/aqi_model.pkl"
)

joblib.dump(
    scaler,
    "models/aqi_scaler.pkl"
)

print("AQI Model Saved Successfully")