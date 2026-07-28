import joblib

from sklearn.metrics import (
    mean_absolute_error,
    r2_score
)

from preprocess import preprocess_data


X_train, X_test, y_train, y_test, scaler = preprocess_data(
    "datasets/pollution/pollution.csv"
)

model = joblib.load(
    "models/aqi_model.pkl"
)

predictions = model.predict(X_test)

mae = mean_absolute_error(
    y_test,
    predictions
)

r2 = r2_score(
    y_test,
    predictions
)

print(f"MAE : {mae:.2f}")
print(f"R2 Score : {r2:.2f}")