from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db():
    return sqlite3.connect("sos.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sos", methods=["POST"])
def sos_alert():
    data = request.json
    name = data["name"]
    lat = data["latitude"]
    lon = data["longitude"]
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    db = get_db()
    cur = db.cursor()

    cur.execute("""
        INSERT INTO alerts (name, latitude, longitude, time)
        VALUES (?, ?, ?, ?)
    """, (name, lat, lon, time))

    db.commit()
    db.close()

    # Simulated notification
    print(f"🚨 SOS ALERT from {name}")
    print(f"📍 Location: https://maps.google.com/?q={lat},{lon}")
    print(f"⏰ Time: {time}")

    return jsonify({"status": "alert_sent"})

if __name__ == "__main__":
    app.run(debug=True)
