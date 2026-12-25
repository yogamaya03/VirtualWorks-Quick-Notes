
r"""Quick Notes application.

Run:
    python app.py

Open http://127.0.0.1:5000
"""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request

DB_PATH = Path(__file__).with_name("notes.db")
MAX_LENGTH = 1000

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/notes")
def list_notes():
    with closing(get_db()) as conn:
        rows = conn.execute("""
            SELECT id, text, created_at
            FROM notes
            ORDER BY id DESC
        """).fetchall()

        return jsonify([dict(row) for row in rows])


@app.post("/notes")
def add_note():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request must contain a valid JSON object."}), 400

    if "text" not in data:
        return jsonify({"error": "The text field is required."}), 400

    if not isinstance(data["text"], str):
        return jsonify({"error": "Note text must be a string."}), 400

    note_text = data["text"].strip()

    if not note_text:
        return jsonify({"error": "Note cannot be empty."}), 400

    if len(note_text) > MAX_LENGTH:
        return jsonify({"error": "Note cannot exceed 1000 characters."}), 400

    with closing(get_db()) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO notes (text) VALUES (?)",
            (note_text,)
        )

        new_note = conn.execute(
            """
            SELECT id, text, created_at
            FROM notes
            WHERE id = ?
            """,
            (cursor.lastrowid,)
        ).fetchone()

        return jsonify(dict(new_note)), 201


init_db()

if __name__ == "__main__":
    app.run(
        debug=True,
        port=int(os.environ.get("PORT", "5000"))
    )
