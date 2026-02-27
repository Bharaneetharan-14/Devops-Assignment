from flask import Flask, jsonify
import os
import redis

app = Flask(__name__)

def get_redis_client():
    return redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)

@app.get("/")
def home():
    r = get_redis_client()
    visits = r.incr("visits")
    return jsonify({"message": "Automation stack app", "visits": visits})

@app.get("/health")
def health():
    try:
        r = get_redis_client()
        r.ping()
        return jsonify({"status": "ok", "redis": "connected"})
    except Exception as exc:
        return jsonify({"status": "degraded", "error": str(exc)}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
