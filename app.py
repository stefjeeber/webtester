import os
import sqlite3
from flask import Flask, render_template

app = Flask(__name__)

DB_DIR = "/app/data"
DB_NAME = f"{DB_DIR}/visitors.db"

os.makedirs(DB_DIR, exist_ok=True)


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stats (
            id INTEGER PRIMARY KEY,
            visits INTEGER NOT NULL
        )
    """)

    cursor.execute("SELECT visits FROM stats WHERE id = 1")
    row = cursor.fetchone()

    if row is None:
        cursor.execute(
            "INSERT INTO stats (id, visits) VALUES (1, 0)"
        )

    conn.commit()
    conn.close()


def increment_visits():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE stats SET visits = visits + 1 WHERE id = 1"
    )

    conn.commit()

    cursor.execute(
        "SELECT visits FROM stats WHERE id = 1"
    )

    visits = cursor.fetchone()[0]

    conn.close()

    return visits


@app.route("/")
def home():
    visits = increment_visits()
    return render_template("index.html", visits=visits)


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)