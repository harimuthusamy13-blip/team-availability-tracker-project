import sqlite3
from pathlib import Path
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB = Path(__file__).with_name("team.db")
SAMPLES = [
    ("Aarav", "Frontend Developer", 1),
    ("Diya", "Backend Developer", 1),
    ("Kabir", "UI/UX Designer", 0),
    ("Meera", "Data Analyst", 1),
    ("Rohan", "QA Engineer", 0),
    ("Ananya", "Project Manager", 1),
]

def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL CHECK (available IN (0,1))
        )""")
        if db.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
            db.executemany(
                "INSERT INTO members(name, role, available) VALUES (?, ?, ?)",
                SAMPLES
            )
        db.commit()

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/members")
def members():
    with connect() as db:
        rows = db.execute(
            "SELECT id, name, role, available FROM members ORDER BY id"
        ).fetchall()
    return jsonify(members=[
        {"id": r["id"], "name": r["name"], "role": r["role"],
         "available": bool(r["available"])} for r in rows
    ])

@app.patch("/members/<int:member_id>")
def update_member(member_id):
    data = request.get_json(silent=True) or {}
    value = data.get("available")
    if not isinstance(value, bool):
        return jsonify(error="available must be true or false"), 400
    with connect() as db:
        cur = db.execute(
            "UPDATE members SET available = ? WHERE id = ?",
            (int(value), member_id)
        )
        if cur.rowcount == 0:
            return jsonify(error="Member not found"), 404
        db.commit()
        row = db.execute(
            "SELECT id, name, role, available FROM members WHERE id = ?",
            (member_id,)
        ).fetchone()
    return jsonify(id=row["id"], name=row["name"], role=row["role"],
                   available=bool(row["available"]))

init_db()

if __name__ == "__main__":
    app.run(debug=True)
