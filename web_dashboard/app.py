import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)


from flask import Flask, render_template, request
from utils.dashboard_data import get_dashboard_data, get_analytics_data, get_pollution_data, get_database_data

app = Flask(__name__)


@app.route("/")
def dashboard():


    data = get_dashboard_data()


    return render_template(
    "dashboard.html",
    **data,
    chartLabels=data["chart_labels"],
    chartValues=data["chart_values"],
    densityChart=data["density_chart"]
)


@app.route("/traffic")
def traffic():

    data = get_dashboard_data()

    return render_template(
        "traffic_monitoring.html",
        **data
    )


@app.route("/pollution")
def pollution():
    data = get_pollution_data()
    return render_template("pollution_prediction.html", **data)



@app.route("/analytics")
def analytics():
    data = get_analytics_data()
    return render_template("analytics.html", **data)




@app.route("/database")
def database():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    search = request.args.get("search", "", type=str).strip()
    filter_congestion = request.args.get("congestion", "", type=str).strip()

    data = get_database_data(
        page=page,
        per_page=per_page,
        search=search,
        filter_congestion=filter_congestion
    )

    return render_template(
        "database.html",
        **data
    )


if __name__ == "__main__":
    app.run(debug=True)