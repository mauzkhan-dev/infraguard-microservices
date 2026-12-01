
from flask import Flask, jsonify
import random

app = Flask(__name__)

quotes = [
    {"text": "Great things never come from comfort zones.", "author": "Unknown"},
    {"text": "Success is the sum of small efforts repeated daily.", "author": "Robert Collier"},
    {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
    {"text": "Dream big and dare to fail.", "author": "Norman Vaughan"},
    {"text": "Stay hungry, stay foolish.", "author": "Steve Jobs"}
]

@app.route("/quote", methods=["GET"])
def get_quote():
    return jsonify(random.choice(quotes))

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

