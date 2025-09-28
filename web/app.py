from flask import Flask, render_template, jsonify, request
from scraper.fetcher import fetch_prices
import csv
import os

app = Flask(__name__)

CSV_FILE = "data/prices.csv"


@app.route('/')
def dashboard():
    return render_template('index.html')


@app.route('/api/prices')
def api_prices():
    dollar, gold, tether = fetch_prices()
    return jsonify({
        "dollar": dollar or "N/A",
        "gold": gold or "N/A",
        "tether": tether or "N/A"
    })


@app.route('/api/history')
def api_history():
    """
    Returns last N rows from CSV for charts.
    Query params:
      - n: number of points (default 100)
    """
    n = int(request.args.get("n", 100))
    data = {"labels": [], "dollar": [], "gold": [], "tether": []}

    if not os.path.isfile(CSV_FILE):
        return jsonify(data)

    rows = []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            rows.append(row)

    # keep only last n
    rows = rows[-n:]

    for row in rows:
        data["labels"].append(row.get("timestamp"))
        # convert to int when possible, skip None/empty

        def to_int(x):
            try:
                return int(x) if x not in (None, "", "N/A") else None
            except ValueError:
                return None

        data["dollar"].append(to_int(row.get("dollar")))
        data["gold"].append(to_int(row.get("gold")))
        data["tether"].append(to_int(row.get("tether")))

    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
