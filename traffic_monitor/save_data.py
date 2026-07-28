import csv
import os
from datetime import datetime

def create_csv():

    file_path = "datasets/traffic_logs/traffic_log.csv"

    if not os.path.exists(file_path):

        with open(file_path, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Time",
                "Vehicle Count",
                "Density",
                "Congestion",
                "Cars",
                "Bikes",
                "Trucks",
                "Buses"
            ])

        print("CSV file created successfully.")

    else:

        print("CSV already exists.")

def save_data(vehicle_count, density, congestion, cars, bikes, trucks, buses):

    file_path = "datasets/traffic_logs/traffic_log.csv"

    current_time = datetime.now().strftime("%H:%M:%S")

    with open(file_path, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            current_time,
            vehicle_count,
            density,
            congestion,
            cars,
            bikes,
            trucks,
            buses
        ])

if __name__ == "__main__":

    create_csv()

    save_data(
    10,
    4,
    "LOW",
    6,
    2,
    1,
    1
)

    save_data(
    15,
    7,
    "MEDIUM",
    9,
    3,
    2,
    1
)

    save_data(
    20,
    11,
    "HIGH",
    12,
    5,
    2,
    1
)

