from flask import Flask, jsonify
import time
import random

app = Flask(__name__)

START_TIME = time.time()

@app.route("/health")
def health():
    # Canary can simulate instability later
    return jsonify(
        status="healthy",
        service="canary",
        uptime_seconds=int(time.time() - START_TIME)
    ), 200

@app.route("/version")
def version():
    return jsonify(
        service="canary",
        version="2.1.0-rc"
    ), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
