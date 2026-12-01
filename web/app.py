
from flask import Flask, render_template
import requests
import os

app = Flask(__name__)

QUOTES_URL = os.environ.get(
    "QUOTES_URL",
    "http://localhost:5000/quote"
)

@app.route("/")
def home():
    try:
        response = requests.get(QUOTES_URL, timeout=5)
        response.raise_for_status()
        quote = response.json()
        error = None
    except requests.RequestException:
        quote = None
        error = "Could not connect to Quotes API."

    return render_template(
        "index.html",
        quote=quote,
        error=error
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)

