/* --------------------------------------------------------------------------
   AI Traffic Monitoring Platform - Main Interaction & Sidebar Toggle Script
   -------------------------------------------------------------------------- */

document.addEventListener("DOMContentLoaded", function () {
    // Initialize Realtime Clock
    initRealtimeClock();

    // Initialize Sidebar Toggle System
    initSidebarToggle();
});

/* Realtime Date & Time Clock */
function initRealtimeClock() {
    updateClock();
    setInterval(updateClock, 1000);
}

function updateClock() {
    const dateEl = document.getElementById("current-date");
    const timeEl = document.getElementById("current-time");

    if (!dateEl || !timeEl) return;

    const now = new Date();

    // Format Date: e.g. July 14, 2025
    const optionsDate = { month: 'long', day: 'numeric', year: 'numeric' };
    dateEl.textContent = now.toLocaleDateString('en-US', optionsDate);

    // Format Time: e.g. 10:30:45 AM
    timeEl.textContent = now.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: true
    });
}

/* Sidebar Toggle Functionality */
function initSidebarToggle() {
    const sidebar = document.getElementById("sidebar");
    const toggleBtn = document.getElementById("sidebar-toggle");
    const closeBtn = document.getElementById("sidebar-close");
    const overlay = document.getElementById("sidebar-overlay");

    if (!sidebar || !toggleBtn) return;

    // Toggle Button Click Handler
    toggleBtn.addEventListener("click", function (e) {
        e.stopPropagation();
        const isMobile = window.innerWidth <= 992;

        if (isMobile) {
            // Mobile mode: slide sidebar in/out with overlay
            const isOpen = sidebar.classList.toggle("show");
            if (overlay) {
                overlay.classList.toggle("active", isOpen);
            }
        } else {
            // Desktop mode: collapse sidebar width
            document.body.classList.toggle("sidebar-collapsed");
        }
    });

    // Close Button Click (Mobile)
    if (closeBtn) {
        closeBtn.addEventListener("click", closeMobileSidebar);
    }

    // Overlay Click (Mobile)
    if (overlay) {
        overlay.addEventListener("click", closeMobileSidebar);
    }

    // Escape Key Handler
    document.addEventListener("keydown", function (e) {
        if (e.key === "Escape") {
            closeMobileSidebar();
        }
    });

    // Helper function to close sidebar on mobile
    function closeMobileSidebar() {
        if (sidebar) sidebar.classList.remove("show");
        if (overlay) overlay.classList.remove("active");
    }

    // Window Resize Handler
    window.addEventListener("resize", function () {
        if (window.innerWidth > 992) {
            closeMobileSidebar();
        }
    });
}

// -----------
// Interactive Chart Scripts 
// -------//
document.addEventListener("DOMContentLoaded", function () {
    const analyticsData = JSON.parse(document.getElementById('analytics-data').textContent);

    // -------------------------------------------------------------
    // 1. Vehicle Count Over Time Chart
    // -------------------------------------------------------------
    const ctxCount = document.getElementById('vehicleCountChart').getContext('2d');
    const blueGradient = ctxCount.createLinearGradient(0, 0, 0, 240);
    blueGradient.addColorStop(0, 'rgba(59, 130, 246, 0.45)');
    blueGradient.addColorStop(1, 'rgba(59, 130, 246, 0.0)');

    const vehicleCountChart = new Chart(ctxCount, {
        type: 'line',
        data: {
            labels: analyticsData.count_labels,
            datasets: [{
                label: 'Vehicles',
                data: analyticsData.count_values,
                borderColor: '#3b82f6',
                borderWidth: 2.5,
                backgroundColor: blueGradient,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#3b82f6',
                pointBorderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: '#0f172a',
                    titleColor: '#8e9cb0',
                    bodyColor: '#ffffff',
                    borderColor: '#3b82f6',
                    borderWidth: 1,
                    padding: 10,
                    displayColors: false,
                    callbacks: {
                        label: function (context) {
                            return context.raw + ' Vehicles';
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: { color: 'rgba(255, 255, 255, 0.05)' },
                    ticks: { color: '#64748b', font: { size: 10 } }
                },
                y: {
                    min: 0,
                    ticks: { stepSize: 50, color: '#64748b', font: { size: 10 } },
                    grid: { color: 'rgba(255, 255, 255, 0.05)' }
                }
            }
        }
    });

    // -------------------------------------------------------------
    // 2. Traffic by Vehicle Type Doughnut Chart
    // -------------------------------------------------------------
    const ctxType = document.getElementById('vehicleTypeChart').getContext('2d');
    new Chart(ctxType, {
        type: 'doughnut',
        data: {
            labels: ['Cars', 'Bikes', 'Trucks', 'Buses'],
            datasets: [{
                data: analyticsData.type_counts,
                backgroundColor: ['#3b82f6', '#10b981', '#f97316', '#8b5cf6'],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '74%',
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: '#0f172a',
                    titleColor: '#ffffff',
                    bodyColor: '#cbd5e1',
                    borderColor: '#334155',
                    borderWidth: 1
                }
            }
        }
    });

    // -------------------------------------------------------------
    // 3. Average Speed Over Time Line Chart
    // -------------------------------------------------------------
    const ctxSpeed = document.getElementById('avgSpeedChart').getContext('2d');
    const greenGradient = ctxSpeed.createLinearGradient(0, 0, 0, 180);
    greenGradient.addColorStop(0, 'rgba(16, 185, 129, 0.35)');
    greenGradient.addColorStop(1, 'rgba(16, 185, 129, 0.0)');

    new Chart(ctxSpeed, {
        type: 'line',
        data: {
            labels: analyticsData.speed_labels,
            datasets: [{
                data: analyticsData.speed_values,
                borderColor: '#10b981',
                borderWidth: 2,
                backgroundColor: greenGradient,
                fill: true,
                tension: 0.35,
                pointBackgroundColor: '#10b981',
                pointRadius: 3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: {
                    grid: { color: 'rgba(255, 255, 255, 0.04)' },
                    ticks: { color: '#64748b', font: { size: 9 } }
                },
                y: {
                    min: 0,
                    max: 80,
                    ticks: { stepSize: 20, color: '#64748b', font: { size: 9 } },
                    grid: { color: 'rgba(255, 255, 255, 0.04)' }
                }
            }
        }
    });

    // -------------------------------------------------------------
    // 4. Congestion Level Over Time Line Chart
    // -------------------------------------------------------------
    const ctxCong = document.getElementById('congestionChart').getContext('2d');
    const orangeGradient = ctxCong.createLinearGradient(0, 0, 0, 180);
    orangeGradient.addColorStop(0, 'rgba(249, 115, 22, 0.35)');
    orangeGradient.addColorStop(1, 'rgba(249, 115, 22, 0.0)');

    new Chart(ctxCong, {
        type: 'line',
        data: {
            labels: analyticsData.congestion_labels,
            datasets: [{
                data: analyticsData.congestion_values,
                borderColor: '#f97316',
                borderWidth: 2,
                backgroundColor: orangeGradient,
                fill: true,
                tension: 0.35,
                pointBackgroundColor: '#f97316',
                pointRadius: 3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: {
                    grid: { color: 'rgba(255, 255, 255, 0.04)' },
                    ticks: { color: '#64748b', font: { size: 9 } }
                },
                y: {
                    min: 0.5,
                    max: 4,
                    ticks: {
                        color: '#64748b',
                        font: { size: 9 },
                        callback: function (value) {
                            if (value === 1) return 'Low';
                            if (value === 2.5) return 'Medium';
                            if (value === 4) return 'High';
                            return '';
                        }
                    },
                    grid: { color: 'rgba(255, 255, 255, 0.04)' }
                }
            }
        }
    });

    // -------------------------------------------------------------
    // 5. Traffic Heatmap Canvas Generator
    // -------------------------------------------------------------
    function renderTrafficHeatmap() {
        const canvas = document.getElementById('heatmapCanvas');
        if (!canvas) return;
        const rect = canvas.parentElement.getBoundingClientRect();
        canvas.width = rect.width;
        canvas.height = rect.height;

        const ctx = canvas.getContext('2d');
        const width = canvas.width;
        const height = canvas.height;

        // Dark map base background
        ctx.fillStyle = '#0a101f';
        ctx.fillRect(0, 0, width, height);

        // Draw Map Grid / Road Overlay Lines
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
        ctx.lineWidth = 4;

        // Diagonal & Horizontal roads
        const roadPaths = [
            // Horizontal roads
            [{ x: 0, y: height * 0.3 }, { x: width, y: height * 0.3 }],
            [{ x: 0, y: height * 0.7 }, { x: width, y: height * 0.7 }],
            // Vertical roads
            [{ x: width * 0.25, y: 0 }, { x: width * 0.25, y: height }],
            [{ x: width * 0.6, y: 0 }, { x: width * 0.6, y: height }],
            [{ x: width * 0.85, y: 0 }, { x: width * 0.85, y: height }],
            // Diagonal roads
            [{ x: 0, y: 0 }, { x: width, y: height * 0.8 }],
            [{ x: width * 0.4, y: 0 }, { x: width, y: height * 0.4 }]
        ];

        roadPaths.forEach(road => {
            ctx.beginPath();
            ctx.moveTo(road[0].x, road[0].y);
            ctx.lineTo(road[1].x, road[1].y);
            ctx.stroke();
        });

        // Heatmap Spots (Glowing radial gradients)
        const heatSpots = [
            { x: width * 0.6, y: height * 0.7, radius: 45, intensity: 1.0 }, // Hot Red Spot
            { x: width * 0.25, y: height * 0.3, radius: 35, intensity: 0.85 }, // Orange/Red
            { x: width * 0.85, y: height * 0.4, radius: 30, intensity: 0.9 }, // Hot Red
            { x: width * 0.4, y: height * 0.5, radius: 25, intensity: 0.7 }, // Green/Yellow
            { x: width * 0.15, y: height * 0.7, radius: 22, intensity: 0.6 } // Green
        ];

        heatSpots.forEach(spot => {
            const grad = ctx.createRadialGradient(spot.x, spot.y, 0, spot.x, spot.y, spot.radius);
            if (spot.intensity > 0.85) {
                grad.addColorStop(0, 'rgba(239, 68, 68, 0.9)');
                grad.addColorStop(0.4, 'rgba(249, 115, 22, 0.7)');
                grad.addColorStop(0.7, 'rgba(234, 179, 8, 0.4)');
                grad.addColorStop(1, 'rgba(16, 185, 129, 0)');
            } else if (spot.intensity > 0.75) {
                grad.addColorStop(0, 'rgba(249, 115, 22, 0.85)');
                grad.addColorStop(0.5, 'rgba(234, 179, 8, 0.5)');
                grad.addColorStop(1, 'rgba(16, 185, 129, 0)');
            } else {
                grad.addColorStop(0, 'rgba(234, 179, 8, 0.8)');
                grad.addColorStop(0.6, 'rgba(16, 185, 129, 0.4)');
                grad.addColorStop(1, 'rgba(16, 185, 129, 0)');
            }

            ctx.fillStyle = grad;
            ctx.beginPath();
            ctx.arc(spot.x, spot.y, spot.radius, 0, Math.PI * 2);
            ctx.fill();
        });
    }

    renderTrafficHeatmap();
    window.addEventListener('resize', renderTrafficHeatmap);
});


//-------------- ///
// pollution script js ///
// ------------ ///


document.addEventListener("DOMContentLoaded", function () {
    // Populate dynamic progress bar widths from data-pct
    document.querySelectorAll('.p-bar-fill[data-pct]').forEach(bar => {
        bar.style.width = bar.getAttribute('data-pct') + '%';
    });

    const rawData = document.getElementById('pollution-chart-data').textContent;
    const chartData = JSON.parse(rawData);

    const ctx = document.getElementById('aqiTrendChart').getContext('2d');

    // Purple Gradient fill matching design
    const purpleGradient = ctx.createLinearGradient(0, 0, 0, 220);
    purpleGradient.addColorStop(0, 'rgba(147, 51, 234, 0.45)');
    purpleGradient.addColorStop(1, 'rgba(147, 51, 234, 0.02)');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: chartData.labels,
            datasets: [{
                label: 'AQI Level',
                data: chartData.values,
                borderColor: '#a855f7',
                borderWidth: 2.5,
                backgroundColor: purpleGradient,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#a855f7',
                pointBorderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: '#0f172a',
                    titleColor: '#8e9cb0',
                    bodyColor: '#ffffff',
                    borderColor: '#a855f7',
                    borderWidth: 1,
                    padding: 10,
                    displayColors: false,
                    callbacks: {
                        label: function (context) {
                            return 'AQI: ' + context.raw;
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: { color: 'rgba(255, 255, 255, 0.04)' },
                    ticks: { color: '#64748b', font: { size: 10 } }
                },
                y: {
                    min: 0,
                    max: 250,
                    ticks: { stepSize: 50, color: '#64748b', font: { size: 10 } },
                    grid: { color: 'rgba(255, 255, 255, 0.04)' }
                }
            }
        }
    });
});