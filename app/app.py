import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "ok",
        "message": "Flask app behind Nginx via Docker Compose",
        "version": os.getenv("APP_VERSION", "v1"),
        "host": socket.gethostname()
    })

@app.route("/health")
def health():
    return "healthy", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
