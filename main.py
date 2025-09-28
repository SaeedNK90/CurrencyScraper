from scraper.fetcher import fetch_prices
from scraper.saver import save_to_csv
from scraper.telegram_bot import send_to_telegram


def run_once():
    dollar, gold, tether = fetch_prices()
    if dollar or gold or tether:
        timestamp = save_to_csv(dollar, gold, tether)
        send_to_telegram(dollar, gold, tether, timestamp)
    else:
        print("Failed to fetch prices.")


if __name__ == "__main__":
    run_once()
