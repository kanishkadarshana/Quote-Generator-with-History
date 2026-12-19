
from flask import Flask, render_template, jsonify, request
import requests
import sqlite3
import random
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

DATABASE = Path(__file__).parent / "quotes.db"
API_URL = "https://dummyjson.com/quotes/random"


# Mood-based original quotes
MOOD_QUOTES = {
    "happy": [
        "Let your happiness shine brighter than your worries.",
        "Collect little moments that make your heart smile.",
        "Happiness grows when you appreciate the beautiful things around you."
    ],
    "sad": [
        "Even the longest rain eventually gives way to sunshine.",
        "You do not have to be strong every single moment. Rest is okay.",
        "Your difficult days do not define your beautiful future."
    ],
    "stressed": [
        "Take a deep breath. You only need to handle one moment at a time.",
        "Slow down. Your peace is more important than rushing.",
        "Not everything needs to be solved today. Give yourself time."
    ],
    "motivated": [
        "Small steps every day can lead to extraordinary destinations.",
        "Your dreams deserve your effort. Keep showing up for yourself.",
        "Believe in your progress, even when it feels slow."
    ],
    "lonely": [
        "You are worthy of love, even on the days you feel unseen.",
        "Your presence matters more than you know.",
        "Sometimes the most important friendship is the one you build with yourself."
    ],
    "confused": [
        "You do not need to see the whole path to take the next step.",
        "Clarity often comes when you give yourself time to think.",
        "It is okay not to have every answer right now."
    ],
    "grateful": [
        "A grateful heart can find beauty in the smallest moments.",
        "Notice the little blessings. They make life meaningful.",
        "The more you appreciate today, the richer your life becomes."
    ],
    "peaceful": [
        "Give yourself permission to enjoy the quiet moments.",
        "Peace begins when you stop fighting every little thing.",
        "A calm heart makes room for beautiful thoughts."
    ]
}


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create or update database table
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quote_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL UNIQUE,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )
    """)

    # Add mood column to existing databases if needed
    columns = [
        column["name"]
        for column in conn.execute(
            "PRAGMA table_info(quote_history)"
        ).fetchall()
    ]

    if "mood" not in columns:
        conn.execute("""
            ALTER TABLE quote_history
            ADD COLUMN mood TEXT DEFAULT 'General'
        """)

    conn.commit()
    conn.close()


# Get the latest 10 quotes
def get_history():
    conn = get_db_connection()

    quotes = conn.execute("""
        SELECT text, author, fetched_at, mood
        FROM quote_history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return [dict(quote) for quote in quotes]


# Save quote to database
def save_quote(quote_text, author, mood="General"):
    fetched_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db_connection()

    conn.execute("""
        INSERT OR IGNORE INTO quote_history
        (text, author, fetched_at, mood)
        VALUES (?, ?, ?, ?)
    """, (quote_text, author, fetched_at, mood))

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Generate a random quote using DummyJSON API
@app.route("/generate")
def generate_quote():

    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()

        data = response.json()

        quote_text = data.get("quote")
        author = data.get("author")

        if not quote_text or not author:
            raise ValueError("Invalid quote response")

        save_quote(quote_text, author, "General")

        return jsonify({
            "success": True,
            "quote": quote_text,
            "author": author,
            "mood": "General",
            "history": get_history()
        })

    except (requests.RequestException, ValueError):

        return jsonify({
            "success": False,
            "message": "Our inspiration is taking a little break! Please try again.",
            "history": get_history()
        })


# Generate a quote based on selected mood
@app.route("/generate-mood", methods=["POST"])
def generate_mood_quote():

    data = request.get_json(silent=True) or {}
    mood = data.get("mood", "").lower().strip()

    if mood not in MOOD_QUOTES:
        return jsonify({
            "success": False,
            "message": "Please select a valid mood."
        }), 400

    quote_text = random.choice(MOOD_QUOTES[mood])
    author = "KANISHANA"

    save_quote(quote_text, author, mood.capitalize())

    return jsonify({
        "success": True,
        "quote": quote_text,
        "author": author,
        "mood": mood.capitalize(),
        "history": get_history()
    })


# Get quote history
@app.route("/history")
def history():
    return jsonify(get_history())


# Initialize database
init_db()


if __name__ == "__main__":
    app.run(debug=True)
