import csv
import os
from datetime import datetime
import config
CSV_PATH = "data/prices.csv"
HEADERS = ["timestamp", "dollar", "gold", "tether"]


def _ensure_header():
    exists = os.path.isfile(CSV_PATH)
    if not exists or os.path.getsize(CSV_PATH) == 0:
        with open(CSV_PATH, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)


def save_to_csv(dollar, gold, tether):
    file_exists = os.path.isfile(config.CSV_FILE)
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")

    with open(config.CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["date", "time", "dollar", "gold", "tether"])
        writer.writerow([date_str, time_str, dollar, gold, tether])
    return f"{date_str} {time_str}"
