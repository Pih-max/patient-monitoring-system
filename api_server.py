from flask import Flask, request, jsonify, send_from_directory
from backend.monitoring_engine import run_monitoring
from backend.video_processor import process_video
from backend.database import create_user, login_user
import threading, sqlite3, pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))

app = Flask(__name__, static_folder=FRONTEND_DIR)

# Serve static files (CSS/JS)
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)

# Pages
@app.route("/")
def login_page():
    return send_from_directory(FRONTEND_DIR, "login.html")

@app.route("/signup")
def signup_page():
    return send_from_directory(FRONTEND_DIR, "signup.html")

@app.route("/user")
def user_page():
    return send_from_directory(FRONTEND_DIR, "user.html")

@app.route("/admin")
def admin_page():
    return send_from_directory(FRONTEND_DIR, "admin.html")

# APIs
@app.route("/signup", methods=["POST"])
def signup_api():
    data = request.json
    create_user(data["name"], data["email"], data["password"], data["role"])
    return jsonify({"message": "Signup successful"})

@app.route("/login", methods=["POST"])
def login_api():
    data = request.json
    user = login_user(data["email"], data["password"])
    if user:
        return jsonify({"status": "success", "role": user[4]})
    return jsonify({"status": "fail"})

@app.route("/start")
def start():
    threading.Thread(target=run_monitoring).start()
    return jsonify({"message": "Monitoring Started"})

@app.route("/video", methods=["POST"])
def video():
    file = request.files["file"]
    file.save("uploaded.mp4")
    threading.Thread(target=process_video, args=("uploaded.mp4",)).start()
    return jsonify({"message": "Video Processing Started"})

@app.route("/report")
def report():
    conn = sqlite3.connect("database/patient.db")
    df = pd.read_sql_query("SELECT * FROM activity_log", conn)
    return df.to_json(orient="records")

if __name__ == "__main__":
    app.run(debug=True)