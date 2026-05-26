from flask import Flask, render_template_string, request, jsonify
import redis
import os
import datetime

app = Flask(__name__)
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

OPTIONS = ["Python", "JavaScript", "Java", "Go", "Rust"]

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>🗳️ DevOps Tech Poll</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { background: #0f172a; color: #e2e8f0; font-family: Arial, sans-serif; padding: 40px; }
        h1 { text-align: center; color: #38bdf8; margin-bottom: 10px; font-size: 2rem; }
        p { text-align: center; color: #64748b; margin-bottom: 40px; }
        .options { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; max-width: 900px; margin: 0 auto; }
        .option { background: #1e293b; border: 2px solid #334155; border-radius: 12px; padding: 30px; text-align: center; cursor: pointer; transition: all 0.3s; }
        .option:hover { border-color: #38bdf8; transform: translateY(-4px); }
        .option h2 { font-size: 1.5rem; margin-bottom: 10px; }
        .option p { color: #94a3b8; font-size: 0.9rem; }
        form { text-align: center; }
        button { background: #38bdf8; color: #0f172a; border: none; padding: 12px 30px; border-radius: 8px; font-size: 1rem; font-weight: bold; cursor: pointer; margin-top: 10px; }
        .voted { border-color: #22c55e !important; background: #1a3a2a !important; }
        a { color: #38bdf8; text-decoration: none; display: block; text-align: center; margin-top: 30px; }
    </style>
</head>
<body>
    <h1>🗳️ DevOps Tech Poll</h1>
    <p>What is your favorite programming language?</p>
    {% if voted %}
    <div style="text-align:center; background:#1a3a2a; border:2px solid #22c55e; border-radius:12px; padding:20px; max-width:400px; margin:0 auto 30px;">
        <h2 style="color:#22c55e">✅ Vote recorded!</h2>
        <p style="color:#94a3b8">You voted for <strong style="color:#38bdf8">{{ voted }}</strong></p>
    </div>
    {% endif %}
    <div class="options">
        {% for option in options %}
        <form method="POST" action="/vote">
            <div class="option {% if voted == option %}voted{% endif %}">
                <h2>{{ option }}</h2>
                <button type="submit" name="vote" value="{{ option }}">Vote</button>
            </div>
        </form>
        {% endfor %}
    </div>
    <a href="http://localhost:5003">📊 View Results →</a>
</body>
</html>
'''

@app.route("/")
def index():
    return render_template_string(HTML, options=OPTIONS, voted=None)

@app.route("/vote", methods=["POST"])
def vote():
    option = request.form.get("vote")
    if option in OPTIONS:
        redis_client.hincrby("votes", option, 1)
        redis_client.lpush("vote_log", f"{datetime.datetime.now().isoformat()} {option}")
    return render_template_string(HTML, options=OPTIONS, voted=option)

@app.route("/api/votes")
def api_votes():
    votes = redis_client.hgetall("votes")
    return jsonify(votes)

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "voting-service"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
