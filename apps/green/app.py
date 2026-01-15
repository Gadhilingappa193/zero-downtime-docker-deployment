from flask import Flask, jsonify
import time

app = Flask(__name__)

START_TIME = time.time()

@app.route("/health")
def health():
    return jsonify(
        status="healthy",
        service="green",
        uptime_seconds=int(time.time() - START_TIME)
    ), 200

@app.route("/version")
def version():
    return jsonify(
        service="green",
        version="2.0.0"
    ), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
