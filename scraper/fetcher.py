import requests
from bs4 import BeautifulSoup

URL = "https://www.tgju.org"


def fetch_prices():
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(URL, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Request error: {e}")
        return None, None, None

    soup = BeautifulSoup(response.text, "html.parser")
    dollar = get_price(soup, "l-price_dollar_rl")
    gold = get_price(soup, "l-geram18")
    tether = get_price(soup, "l-crypto-tether-irr")
    return dollar, gold, tether


def get_price(soup, element_id):
    tag = soup.find(id=element_id)
    if tag:
        price_tag = tag.find("span", class_="info-price")
        if price_tag:
            return price_tag.text.strip().replace(",", "")
    return None
