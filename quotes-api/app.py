
import os
import time
import random

import psycopg2
from psycopg2 import OperationalError
from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "quotesdb"),
    "user": os.getenv("DB_USER", "quotesuser"),
    "password": os.getenv("DB_PASSWORD"),
}

seed_quotes = [
    ("Great things never come from comfort zones.", "Unknown"),
    ("Success is the sum of small efforts repeated daily.", "Robert Collier"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
]


def get_connection():
    return psycopg2.connect(**DATABASE_CONFIG)


def init_db():
    # Wait for PostgreSQL to become available.
    for attempt in range(30):
        try:
            connection = get_connection()
            break
        except OperationalError:
            if attempt == 29:
                raise
            print("Waiting for PostgreSQL...")
            time.sleep(2)

    with connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS quotes (
                    id SERIAL PRIMARY KEY,
                    text TEXT NOT NULL,
                    author TEXT NOT NULL
                )
            """)

            cursor.execute("SELECT COUNT(*) FROM quotes")
            count = cursor.fetchone()[0]

            # Seed sample quotes only when the table is empty.
            if count == 0:
                cursor.executemany(
                    "INSERT INTO quotes (text, author) VALUES (%s, %s)",
                    seed_quotes
                )
                print("Sample quotes inserted successfully.")

    connection.close()


@app.route("/quote", methods=["GET"])
def get_quote():
    connection = get_connection()

    with connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT text, author
                FROM quotes
                ORDER BY RANDOM()
                LIMIT 1
            """)
            quote = cursor.fetchone()

    connection.close()

    if quote is None:
        return jsonify({"error": "No quotes available"}), 404

    return jsonify({"text": quote[0], "author": quote[1]})


@app.route("/quote", methods=["POST"])
def add_quote():
    data = request.get_json(silent=True) or {}

    text = data.get("text", "").strip()
    author = data.get("author", "Unknown").strip() or "Unknown"

    if not text:
        return jsonify({
            "error": "Quote text is required."
        }), 400

    connection = None

    try:
        connection = get_connection()

        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO quotes (text, author)
                    VALUES (%s, %s)
                    RETURNING id, text, author
                    """,
                    (text, author)
                )
                quote = cursor.fetchone()

        return jsonify({
            "id": quote[0],
            "text": quote[1],
            "author": quote[2]
        }), 201

    except psycopg2.Error:
        app.logger.exception("Database error while saving quote")
        return jsonify({
            "error": "Database error. Could not save the quote."
        }), 500

    finally:
        if connection is not None:
            connection.close()
@app.route("/health", methods=["GET"])
def health():
    try:
        connection = get_connection()
        connection.close()
        return jsonify({"status": "healthy"})
    except OperationalError:
        return jsonify({"status": "database unavailable"}), 503


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=False)


