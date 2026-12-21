
from flask import Flask, render_template, request, redirect
import sqlite3
from contextlib import closing

app = Flask(__name__)

def init_db():
    with closing(sqlite3.connect("agriculture.db")) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farmer TEXT,
                crop TEXT,
                moisture REAL,
                temperature REAL,
                humidity REAL,
                status TEXT
            )
        """)

@app.route("/", methods=["GET", "POST"])
def index():
    with closing(sqlite3.connect("agriculture.db")) as conn, conn:
        if request.method == "POST":
            farmer = request.form["farmer"]
            crop = request.form["crop"]
            moisture = float(request.form["moisture"])
            temperature = float(request.form["temperature"])
            humidity = float(request.form["humidity"])

            if moisture < 30:
                status = "Irrigation Required"
            elif moisture > 70:
                status = "Excess Water"
            else:
                status = "Optimal Moisture"

            conn.execute("""
                INSERT INTO readings
                (farmer, crop, moisture, temperature, humidity, status)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (farmer, crop, moisture, temperature, humidity, status))

            return redirect("/")

        readings = conn.execute(
            "SELECT * FROM readings ORDER BY id DESC"
        ).fetchall()

    return render_template("index.html", readings=readings)

@app.route("/health")
def health():
    return {"status": "healthy"}

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
