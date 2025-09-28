import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_to_telegram(dollar, gold, tether, timestamp):
    if not TOKEN or not CHAT_ID:
        print("Telegram token or chat ID not set.")
        return

    message = (
        f"💹 Currency Update ({timestamp})\n"
        f"💵 Dollar: {dollar or 'N/A'}\n"
        f"🥇 Gold: {gold or 'N/A'}\n"
        f"💲 Tether: {tether or 'N/A'}"
    )

    try:
        response = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": message},
            timeout=10
        )
        if response.status_code == 200:
            print("✅ Message sent to Telegram")
        else:
            print(f"Telegram error {response.status_code}: {response.text}")
    except requests.RequestException as e:
        print(f"Telegram request failed: {e}")
