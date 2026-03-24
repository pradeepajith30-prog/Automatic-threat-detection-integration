from flask import Flask, jsonify, render_template_string
import mysql.connector

app = Flask(__name__)

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pradeep@44",
        database="threatintel"
    )

# 🔥 API: Alerts
@app.route('/api/alerts')
def get_alerts():
    db = connect_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT matched_indicator, log_line, timestamp
        FROM alerts
        ORDER BY timestamp DESC
        LIMIT 10
    """)

    alerts = cursor.fetchall()

    # 🔥 FIX TYPE + SEVERITY (NO DB COLUMN NEEDED)
    for alert in alerts:
        log = alert["log_line"].lower()

        if "attack" in log:
            alert["type"] = "Active Attack"
            alert["severity"] = "HIGH"
        elif "malicious" in log:
            alert["type"] = "Malicious Activity"
            alert["severity"] = "HIGH"
        elif "ddos" in log or "traffic" in log:
            alert["type"] = "DDoS"
            alert["severity"] = "MEDIUM"
        elif "login" in log:
            alert["type"] = "Login Attempt"
            alert["severity"] = "LOW"
        else:
            alert["type"] = "Suspicious Behavior"
            alert["severity"] = "MEDIUM"

    db.close()
    return jsonify(alerts)


# 🔥 MAIN PAGE
@app.route('/')
def index():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Threat Intel</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<style>
body {
    margin: 0;
    font-family: 'Segoe UI';
    background: radial-gradient(circle at top, #1e1b4b, #020617);
    color: white;
}

/* NAVBAR */
.navbar {
    display: flex;
    justify-content: space-between;
    padding: 20px 60px;
    background: rgba(255,255,255,0.03);
}

.logo {
    font-size: 20px;
    font-weight: bold;
    color: #c4b5fd;
}

.nav-btn {
    padding: 10px 18px;
    border-radius: 8px;
    background: linear-gradient(90deg,#8b5cf6,#6366f1);
    color: white;
    border: none;
}

/* HERO */
.hero {
    padding: 80px 60px;
}

.hero h1 {
    font-size: 56px;
    background: linear-gradient(90deg,#c4b5fd,#a78bfa);
    -webkit-background-clip: text;
    color: transparent;
    text-shadow: 0 0 20px rgba(139,92,246,0.4);
}

.hero p {
    color: #94a3b8;
}

/* CONTENT */
.container {
    padding: 0 40px 60px;
}

.card {
    margin-top: 30px;
    padding: 30px;
    background: rgba(255,255,255,0.04);
    border-radius: 16px;
}

/* GRAPH */
.chart-container {
    height: 320px;
}

/* TABLE */
table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 12px;
}

th { color: #94a3b8; }

tr {
    border-top: 1px solid rgba(255,255,255,0.05);
}

tr:hover {
    background: rgba(139,92,246,0.08);
}

.high { color: red; font-weight:bold; }
.medium { color: orange; font-weight:bold; }
.low { color: lightgreen; font-weight:bold; }
</style>
</head>

<body>

<div class="navbar">
    <div class="logo">Threat Intel</div>
    <button class="nav-btn">Live Monitoring</button>
</div>

<div class="hero">
    <h1>Threat Intelligence Dashboard</h1>
    <p>Real-time cyber attack monitoring with intelligent detection and insights.</p>
</div>

<div class="container">

    <!-- TABLE -->
    <div class="card">
        <h2>🚨 Recent Detections</h2>

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>IP</th>
                    <th>Type</th>
                    <th>Severity</th>
                    <th>Log</th>
                    <th>Time</th>
                </tr>
            </thead>
            <tbody id="tableBody"></tbody>
        </table>
    </div>

    <!-- GRAPH -->
    <div class="card">
        <h2>📊 Attack Analytics</h2>
        <div class="chart-container">
            <canvas id="chart"></canvas>
        </div>
    </div>

</div>

<script>
let chart;

// 🔥 GRAPH BASED ON TYPE
async function loadChart() {
    const res = await fetch('/api/alerts');
    const data = await res.json();

    let counts = {};

    data.forEach(row => {
        if (!counts[row.type]) counts[row.type] = 0;
        counts[row.type]++;
    });

    const labels = Object.keys(counts);
    const values = Object.values(counts);

    const ctx = document.getElementById('chart').getContext('2d');

    if (!chart) {
        chart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    data: new Array(values.length).fill(0),
                    backgroundColor: '#8b5cf6',
                    borderRadius: 8,
                    barThickness: 25
                }]
            },
            options: {
                maintainAspectRatio: false,
                animation: { duration: 1000 },
                plugins: { legend: { display: false } },
                scales: {
                    y: { beginAtZero: true }
                }
            }
        });

        setTimeout(() => {
            chart.data.datasets[0].data = values;
            chart.update();
        }, 300);

        return;
    }

    chart.data.labels = labels;
    chart.data.datasets[0].data = values;
    chart.update();
}

// 🔥 TABLE
async function loadAlerts() {
    const res = await fetch('/api/alerts');
    const data = await res.json();

    let html = "";

    data.forEach((row, index) => {
        html += `
        <tr>
            <td>${index+1}</td>
            <td>${row.matched_indicator}</td>
            <td>${row.type}</td>
            <td class="${row.severity.toLowerCase()}">${row.severity}</td>
            <td>${row.log_line}</td>
            <td>${row.timestamp}</td>
        </tr>`;
    });

    document.getElementById("tableBody").innerHTML = html;
}

// 🔥 AUTO REFRESH
function startLive() {
    loadChart();
    loadAlerts();

    setInterval(() => {
        loadChart();
        loadAlerts();
    }, 3000);
}

startLive();
</script>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)