from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import random
import time

app = Flask(__name__)

REQUEST_COUNT = Counter("app_requests_total", "Total app requests", ["endpoint", "method", "status"])
REQUEST_LATENCY = Histogram("app_request_duration_seconds", "Request duration", ["endpoint"])

@app.get("/")
def home():
    start = time.time()
    try:
        # Simulated work
        time.sleep(random.uniform(0.05, 0.3))
        REQUEST_COUNT.labels(endpoint="/", method="GET", status="200").inc()
        return jsonify({"message": "Monitoring demo app"})
    finally:
        REQUEST_LATENCY.labels(endpoint="/").observe(time.time() - start)

@app.get("/health")
def health():
    REQUEST_COUNT.labels(endpoint="/health", method="GET", status="200").inc()
    return jsonify({"status": "ok"})

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
