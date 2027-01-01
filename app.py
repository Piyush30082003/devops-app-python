from flask import Flask
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Counts visits to the home page
VISITS = Counter("app_visits_total", "Total visits to home page")

@app.route("/")
def home():
    VISITS.inc()
    return "Hello from my DevOps app!"

@app.route("/health")
def health():
    return "OK"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)