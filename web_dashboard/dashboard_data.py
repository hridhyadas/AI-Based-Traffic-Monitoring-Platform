from utils import live_data
import csv
import os

def get_dashboard_data():

    return {
        "vehicle_count": live_data.vehicle_count,
        "vehicle_density": live_data.vehicle_density,
        "cars": live_data.cars,
        "bikes": live_data.bikes,
        "trucks": live_data.trucks,
        "buses": live_data.buses,

        # Pollution (still dummy for now)
        "predicted_aqi": 142,

        # Traffic status
        "congestion_level": live_data.congestion,

        "fps": round(live_data.fps, 1),
        "status": live_data.status
    }

CSV_PATH = "datasets/traffic_logs/traffic_log.csv"


def get_vehicle_chart_data():

    labels = []
    values = []

    if not os.path.exists(CSV_PATH):
        return labels, values

    with open(CSV_PATH, "r") as file:

        reader = list(csv.DictReader(file))

        # Get last 10 records
        last_rows = reader[-10:]

        for row in last_rows:

            labels.append(row["Time"])
            values.append(int(row["Vehicle Count"]))

    return labels, values