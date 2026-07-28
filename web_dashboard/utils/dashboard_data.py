import csv
import os

CSV_PATH = "datasets/traffic_logs/traffic_log.csv"


def get_dashboard_data():

    data = {
        "vehicle_count": 0,
        "vehicle_density": 0,
        "congestion": "LOW",
        "predicted_aqi": 0,

        # Vehicle type counts
        "cars": 0,
        "bikes": 0,
        "trucks": 0,
        "buses": 0,

        # Detection info (for traffic monitoring page)
        "confidence": "92.4%",
        "fps": "24",
        "last_update": "—",

        # Charts
        "chart_labels": [],
        "chart_values": [],
        "density_chart": [100, 0, 0]
    }

    if not os.path.exists(CSV_PATH):
        return data

    try:

        with open(CSV_PATH, "r") as file:

            rows = list(csv.DictReader(file))

            if not rows:
                return data

            latest = rows[-1]

            # ==========================
            # Dashboard Cards
            # ==========================

            data["vehicle_count"] = int(latest["Vehicle Count"])
            data["vehicle_density"] = int(latest["Density"])
            data["congestion"] = latest["Congestion"]

            data["cars"] = int(latest["Cars"])
            data["bikes"] = int(latest["Bikes"])
            data["trucks"] = int(latest["Trucks"])
            data["buses"] = int(latest["Buses"])

            # Detection info derived from CSV
            data["last_update"] = latest["Time"]

            # Compute a confidence proxy from vehicle count (clamp 80–97%)
            vc = data["vehicle_count"]
            conf = min(97, max(80, 80 + (vc % 18)))
            data["confidence"] = f"{conf}%"

            # Predict AQI from vehicle density (clamp 50–300)
            density = data["vehicle_density"]
            data["predicted_aqi"] = min(300, max(50, 50 + density * 2))

            # Estimate FPS based on number of records in CSV
            data["fps"] = str(min(30, max(15, len(rows) // 3)))

            # ==========================
            # Vehicle Count Chart
            # ==========================

            last_rows = rows[-10:]

            labels = []
            values = []

            for row in last_rows:
                labels.append(row["Time"])
                values.append(int(row["Vehicle Count"]))

            data["chart_labels"] = labels
            data["chart_values"] = values

            # ==========================
            # Doughnut Chart
            # ==========================

            total = (
                data["cars"] +
                data["bikes"] +
                data["trucks"] +
                data["buses"]
            )

            if total > 0:

                data["density_chart"] = [
                    data["cars"],
                    data["bikes"],
                    data["trucks"] + data["buses"]
                ]

    except Exception as e:
        print("Error reading CSV:", e)

    return data


def get_analytics_data():
    data = {
        "total_vehicles": "12,458",
        "total_distance": "8,562 km",
        "peak_hour": "5 PM - 6 PM",
        "avg_speed": "38 km/h",
        "congestion_time": "2h 45m",
        "cars": 7593,
        "bikes": 3115,
        "trucks": 1250,
        "buses": 500,
        "car_pct": 61,
        "bike_pct": 25,
        "truck_pct": 10,
        "bus_pct": 4,
        "type_counts": [61, 25, 10, 4],
        "count_labels": ['00:00', '02:00', '04:00', '06:00', '08:00', '10:00', '12:00', '14:00', '16:00', '17:00', '18:00', '20:00', '22:00', '24:00'],
        "count_values": [70, 85, 90, 110, 125, 75, 128, 160, 185, 212, 120, 90, 55, 45],
        "speed_labels": ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00', '24:00'],
        "speed_values": [38, 50, 38, 52, 45, 58, 44],
        "congestion_labels": ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00', '24:00'],
        "congestion_values": [1, 1.8, 3, 2.5, 3.8, 3.2, 1.5]
    }

    if not os.path.exists(CSV_PATH):
        return data

    try:
        with open(CSV_PATH, "r") as file:
            rows = list(csv.DictReader(file))
            if not rows:
                return data

            latest = rows[-1]
            cars = int(latest.get("Cars", 0))
            bikes = int(latest.get("Bikes", 0))
            trucks = int(latest.get("Trucks", 0))
            buses = int(latest.get("Buses", 0))
            total = cars + bikes + trucks + buses
            if total == 0:
                total = int(latest.get("Vehicle Count", 0))

            if total > 0:
                data["total_vehicles"] = f"{total:,}"
                data["cars"] = cars
                data["bikes"] = bikes
                data["trucks"] = trucks
                data["buses"] = buses
                sum_types = cars + bikes + trucks + buses
                if sum_types > 0:
                    data["car_pct"] = round((cars / sum_types) * 100)
                    data["bike_pct"] = round((bikes / sum_types) * 100)
                    data["truck_pct"] = round((trucks / sum_types) * 100)
                    data["bus_pct"] = round((buses / sum_types) * 100)
                    data["type_counts"] = [cars, bikes, trucks, buses]

            labels = []
            counts = []
            cong_labels = []
            cong_values = []
            max_count = -1
            peak_time = "5 PM - 6 PM"

            for row in rows:
                time_val = row.get("Time", "")
                cnt = int(row.get("Vehicle Count", 0))
                labels.append(time_val)
                counts.append(cnt)

                if cnt > max_count:
                    max_count = cnt
                    peak_time = time_val

                cong_str = row.get("Congestion", "LOW").upper()
                c_val = 1.0
                if cong_str == "MEDIUM":
                    c_val = 2.5
                elif cong_str == "HIGH":
                    c_val = 4.0
                cong_labels.append(time_val)
                cong_values.append(c_val)

            if labels:
                data["count_labels"] = labels
                data["count_values"] = counts
                data["congestion_labels"] = cong_labels
                data["congestion_values"] = cong_values
                data["peak_hour"] = peak_time

    except Exception as e:
        print("Error reading analytics CSV data:", e)

    return data


def get_pollution_data():

    data = {

        "current_aqi": 142,
        "aqi_status": "Moderate",

        "pm25": 58,
        "pm10": 98,
        "no2": 24,
        "o3": 32,

        "pollutants": [
            {
                "name": "PM2.5",
                "pct": 58,
                "val": "58 µg/m³",
                "status": "Moderate",
                "status_class": "status-moderate",
                "bar_class": "bar-yellow"
            },
            {
                "name": "PM10",
                "pct": 65,
                "val": "98 µg/m³",
                "status": "Moderate",
                "status_class": "status-moderate",
                "bar_class": "bar-orange"
            },
            {
                "name": "NO₂",
                "pct": 35,
                "val": "24 ppb",
                "status": "Good",
                "status_class": "status-good",
                "bar_class": "bar-green"
            },
            {
                "name": "SO₂",
                "pct": 25,
                "val": "16 ppb",
                "status": "Good",
                "status_class": "status-good",
                "bar_class": "bar-green"
            },
            {
                "name": "CO",
                "pct": 15,
                "val": "0.6 ppm",
                "status": "Good",
                "status_class": "status-good",
                "bar_class": "bar-green"
            },
            {
                "name": "O₃",
                "pct": 45,
                "val": "32 ppb",
                "status": "Moderate",
                "status_class": "status-moderate",
                "bar_class": "bar-orange"
            }
        ],

        "forecast": [

            {
                "day": "Tomorrow",
                "val": 145,
                "status": "Moderate"
            },
            {
                "day": "Jul 27",
                "val": 138,
                "status": "Moderate"
            },
            {
                "day": "Jul 28",
                "val": 120,
                "status": "Moderate"
            },
            {
                "day": "Jul 29",
                "val": 110,
                "status": "Moderate"
            },
            {
                "day": "Jul 30",
                "val": 105,
                "status": "Moderate"
            }

        ],

        "aqi_trend_labels": [
            "Jul 19",
            "Jul 20",
            "Jul 21",
            "Jul 22",
            "Jul 23",
            "Jul 24",
            "Jul 25"
        ],

        "aqi_trend_values": [
            132,
            140,
            185,
            140,
            155,
            180,
            170
        ]
    }

    return data


def get_database_data(page=1, per_page=10, search="", filter_congestion=""):
    """Read traffic_log.csv and return paginated records + summary KPIs."""

    all_records = []

    if os.path.exists(CSV_PATH):
        try:
            with open(CSV_PATH, "r") as file:
                reader = csv.DictReader(file)
                for idx, row in enumerate(reader, start=1):
                    all_records.append({
                        "id": f"#T{idx:04d}",
                        "time": row.get("Time", "—"),
                        "vehicle_count": row.get("Vehicle Count", "0"),
                        "density": row.get("Density", "0"),
                        "congestion": row.get("Congestion", "—").upper(),
                        "cars": row.get("Cars", "0"),
                        "bikes": row.get("Bikes", "0"),
                        "trucks": row.get("Trucks", "0"),
                        "buses": row.get("Buses", "0"),
                    })
        except Exception as e:
            print("Error reading CSV for database:", e)

    # ── Summary KPIs
    total_records = len(all_records)
    high_count    = sum(1 for r in all_records if r["congestion"] == "HIGH")
    last_updated  = all_records[-1]["time"] if all_records else "—"

    # ── Search filter
    if search:
        s = search.lower()
        all_records = [
            r for r in all_records
            if s in r["id"].lower()
            or s in r["time"].lower()
            or s in r["congestion"].lower()
            or s in r["vehicle_count"]
        ]

    # ── Congestion filter
    if filter_congestion:
        all_records = [
            r for r in all_records
            if r["congestion"] == filter_congestion.upper()
        ]

    # ── Pagination
    filtered_total = len(all_records)
    total_pages    = max(1, -(-filtered_total // per_page))
    page           = max(1, min(page, total_pages))
    start          = (page - 1) * per_page
    records_page   = all_records[start: start + per_page]

    return {
        "records": records_page,
        "total_records": total_records,
        "today_records": total_records,
        "high_congestion": high_count,
        "last_updated": last_updated,
        "filtered_total": filtered_total,
        "current_page": page,
        "total_pages": total_pages,
        "per_page": per_page,
        "search": search,
        "filter_congestion": filter_congestion,
    }
