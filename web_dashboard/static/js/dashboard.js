/* --------------------------------------------------------------------------
   Dashboard Chart.js & Gauge Render Script
   -------------------------------------------------------------------------- */

document.addEventListener("DOMContentLoaded", function () {
    // 1. Draw Congestion Speedometer Gauge on Canvas
    drawCongestionGauge();

    // 2. Vehicle Count Line Chart
    initVehicleCountChart();

    // 3. Traffic Density Doughnut Chart
    initTrafficDensityChart();

    // 4. AQI Trend Line Chart
    initAQITrendChart();
});

/* Draw Semi-Circular Gauge with Needle */
function drawCongestionGauge() {
    const canvas = document.getElementById("congestionGaugeCanvas");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");

    const centerX = canvas.width / 2;
    const centerY = canvas.height - 15;
    const radius = 95;
    const lineWidth = 18;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Background track arc
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, Math.PI, 2 * Math.PI, false);
    ctx.lineWidth = lineWidth;
    ctx.strokeStyle = "rgba(255, 255, 255, 0.05)";
    ctx.stroke();

    // Colored gradient arc (Green -> Yellow -> Orange -> Red)
    const gradient = ctx.createLinearGradient(0, 0, canvas.width, 0);
    gradient.addColorStop(0, "#10b981");
    gradient.addColorStop(0.4, "#f59e0b");
    gradient.addColorStop(0.7, "#f97316");
    gradient.addColorStop(1, "#ef4444");

    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, Math.PI, 1.85 * Math.PI, false);
    ctx.lineWidth = lineWidth;
    ctx.strokeStyle = gradient;
    ctx.lineCap = "round";
    ctx.stroke();

    // Draw Gauge Needle pointing towards HIGH (~150 deg)
    const needleAngle = Math.PI + (0.78 * Math.PI); // ~78% around the semi-circle
    const needleLength = radius - 15;

    const needleX = centerX + needleLength * Math.cos(needleAngle);
    const needleY = centerY + needleLength * Math.sin(needleAngle);

    ctx.save();
    ctx.beginPath();
    ctx.moveTo(centerX, centerY);
    ctx.lineTo(needleX, needleY);
    ctx.lineWidth = 4;
    ctx.strokeStyle = "#ffffff";
    ctx.shadowColor = "#ffffff";
    ctx.shadowBlur = 10;
    ctx.stroke();

    // Center pivot cap
    ctx.beginPath();
    ctx.arc(centerX, centerY, 7, 0, 2 * Math.PI);
    ctx.fillStyle = "#ffffff";
    ctx.fill();
    ctx.restore();
}

/* Vehicle Count Over Time Line Chart */
function initVehicleCountChart() {
    const ctx = document.getElementById("vehicleCountChart");
    if (!ctx) return;

    const chartCtx = ctx.getContext("2d");
    const fillGradient = chartCtx.createLinearGradient(0, 0, 0, 180);
    fillGradient.addColorStop(0, "rgba(59, 130, 246, 0.4)");
    fillGradient.addColorStop(1, "rgba(59, 130, 246, 0.0)");

    new Chart(ctx, {
        type: "line",

        data: {

            labels: window.dashboardChartLabels,

            datasets: [{
                data: window.dashboardChartValues,

                borderColor: "#3b82f6",
                borderWidth: 2.5,
                backgroundColor: fillGradient,
                fill: true,
                tension: 0.4,
                pointRadius: 0,
                pointHoverRadius: 5
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: {
                    grid: { display: false, drawBorder: false },
                    ticks: { color: "#8e9cb0", font: { size: 10 } }
                },
                y: {
                    min: 0,
                    max: 200,
                    ticks: { stepSize: 50, color: "#8e9cb0", font: { size: 10 } },
                    grid: { color: "rgba(255, 255, 255, 0.04)" }
                }
            }
        }
    });
}

/* Traffic Density Doughnut Chart */
function initTrafficDensityChart() {
    const ctx = document.getElementById("trafficDensityChart");
    if (!ctx) return;

    new Chart(ctx, {
        type: "doughnut",
        data: {
            labels: ["Low", "Medium", "High"],
            datasets: [{
                data: window.densityChart,
                backgroundColor: ["#10b981", "#f59e0b", "#ef4444"],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: "76%",
            plugins: { legend: { display: false } }
        }
    });

    document.getElementById("lowDensity").innerText =
        window.densityChart[0] + "%";

    document.getElementById("mediumDensity").innerText =
        window.densityChart[1] + "%";

    document.getElementById("highDensity").innerText =
        window.densityChart[2] + "%";
}

/* AQI Trend Line Chart */
function initAQITrendChart() {
    const ctx = document.getElementById("aqiTrendChart");
    if (!ctx) return;

    const chartCtx = ctx.getContext("2d");
    const fillGradient = chartCtx.createLinearGradient(0, 0, 0, 180);
    fillGradient.addColorStop(0, "rgba(139, 92, 246, 0.4)");
    fillGradient.addColorStop(1, "rgba(139, 92, 246, 0.0)");

    new Chart(ctx, {
        type: "line",
        data: {
            labels: ["09:30", "09:45", "10:00", "10:15", "10:30"],
            datasets: [{
                data: [110, 148, 130, 160, 142],
                borderColor: "#8b5cf6",
                borderWidth: 2.5,
                backgroundColor: fillGradient,
                fill: true,
                tension: 0.4,
                pointRadius: 0,
                pointHoverRadius: 5
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: {
                    grid: { display: false, drawBorder: false },
                    ticks: { color: "#8e9cb0", font: { size: 10 } }
                },
                y: {
                    min: 0,
                    max: 200,
                    ticks: { stepSize: 50, color: "#8e9cb0", font: { size: 10 } },
                    grid: { color: "rgba(255, 255, 255, 0.04)" }
                }
            }
        }
    });
}
