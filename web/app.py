
from flask import Flask, render_template, request, redirect, url_for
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
        error = "Quotes are unavailable right now. Please try again later."

    message = request.args.get("message")

    return render_template(
        "index.html",
        quote=quote,
        error=error,
        message=message
    )


@app.route("/add-quote", methods=["POST"])
def add_quote():
    text = request.form.get("text", "").strip()
    author = request.form.get("author", "").strip() or "Unknown"

    if not text:
        return redirect(url_for("home", message="Please enter a quote."))

    try:
        response = requests.post(
            QUOTES_URL,
            json={"text": text, "author": author},
            timeout=5
        )
        response.raise_for_status()

        return redirect(
            url_for("home", message="Your quote was submitted successfully!")
        )

    except requests.RequestException:
        return redirect(
            url_for("home", message="Could not submit your quote. Please try again.")
        )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)

