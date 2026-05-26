from flask import Flask, jsonify, render_template_string
import redis
import datetime

app = Flask(__name__)
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Voting Results</title>
    <style>
        body { background: #0f172a; color: #e2e8f0; font-family: Arial, sans-serif; padding: 40px; }
        h1 { text-align: center; color: #38bdf8; margin-bottom: 10px; }
        .sub { text-align: center; color: #64748b; margin-bottom: 40px; }
        .results { max-width: 700px; margin: 0 auto; }
        .result { background: #1e293b; border-radius: 12px; padding: 20px; margin-bottom: 16px; }
        .result-header { display: flex; justify-content: space-between; margin-bottom: 10px; }
        .bar-bg { background: #334155; border-radius: 8px; height: 12px; }
        .bar { height: 12px; border-radius: 8px; background: #38bdf8; }
        .total { text-align: center; color: #64748b; margin-top: 30px; }
        a { color: #38bdf8; text-decoration: none; display: block; text-align: center; margin-top: 20px; }
    </style>
    <meta http-equiv="refresh" content="3">
</head>
<body>
    <h1>Live Voting Results</h1>
    <p class="sub">Auto-refreshes every 3 seconds</p>
    <div class="results">
        {% for option, count, percent in results %}
        <div class="result">
            <div class="result-header">
                <span>{{ option }}</span>
                <span style="color:#38bdf8">{{ count }} votes ({{ percent }}%)</span>
            </div>
            <div class="bar-bg">
                <div class="bar" style="width:{{ percent }}%"></div>
            </div>
        </div>
        {% endfor %}
    </div>
    <p class="total">Total votes: {{ total }}</p>
    <p class="total">Updated: {{ timestamp }}</p>
    <a href="http://localhost:5002">Go Vote</a>
</body>
</html>
"""

@app.route("/")
def results():
    votes = redis_client.hgetall("votes")
    total = sum(int(v) for v in votes.values()) if votes else 0
    options = ["Python", "JavaScript", "Java", "Go", "Rust"]
    results = []
    for option in options:
        count = int(votes.get(option, 0))
        percent = round((count / total * 100), 1) if total > 0 else 0
        results.append((option, count, percent))
    results.sort(key=lambda x: x[1], reverse=True)
    return render_template_string(HTML, results=results, total=total,
        timestamp=datetime.datetime.now().strftime('%H:%M:%S'))

@app.route("/api/results")
def api_results():
    votes = redis_client.hgetall("votes")
    total = sum(int(v) for v in votes.values()) if votes else 0
    return jsonify({"votes": votes, "total": total})

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "results-service"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
