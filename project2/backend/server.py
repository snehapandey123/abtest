from flask import Flask, request, jsonify
from flask_cors import CORS
import csv
import os

app = Flask(__name__)
CORS(app)  # <-- allow frontend JS to send requests

DATA_FILE = "events.csv"

# Initialize CSV if it doesn't exist
if not os.path.exists("events.csv"):
    with open("events.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["visitor_id", "variant", "event_type", "timestamp"])

@app.route("/log", methods=["POST"])
def log_event():
    data = request.get_json()
    required = ["visitor_id", "variant", "event_type", "timestamp"]
    if not all(k in data for k in required):
        return jsonify({"status": "error", "message": "Missing fields"}), 400
    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            data["visitor_id"],
            data["variant"],
            data["event_type"],
            data["timestamp"]
        ])
    return jsonify({"status": "success"}), 200

from flask import Flask, request, jsonify
from flask_cors import CORS
import csv, datetime

app = Flask(__name__)
CORS(app)

# your routes here...

# 🚫 don't add waitress / app.run here
# Render will start this with: gunicorn server:app