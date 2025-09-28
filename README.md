# CurrencyScraper 💹

CurrencyScraper is a Python project that fetches Dollar, Gold, and Tether prices from(https://www.tgju.org), saves them into CSV, sends updates to Telegram, and displays them on a Flask dashboard.

## Features
- 📊 Scrapes Dollar, Gold (18K), and Tether prices
- 💾 Saves data into `data/prices.csv`
- 🤖 Sends notifications to Telegram
- 🌐 Flask dashboard for live view
- 🛡️ Secure with `.env` for sensitive data

## Installation

```bash
git clone https://github.com/SaeedNK90/CurrencyScraper.git
cd CurrencyScraper
pip install -r requirements.txt
```

## Setup
Create a `.env` file in the project root:

```env
TELEGRAM_BOT_TOKEN=your_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
```

## Run Scraper
```bash
python main.py
```

## Run Flask Dashboard
```bash
python -m web.app
```

Open your browser at: [http://127.0.0.1:5000]