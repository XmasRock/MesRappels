import requests
from services.email_service import send_email


def get_bitcoin_price() -> float | None:
    """Récupère le prix du Bitcoin en EUR via CoinGecko."""
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": "bitcoin", "vs_currencies": "eur"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["bitcoin"]["eur"]
    except Exception as e:
        print(f"Erreur récupération prix Bitcoin: {e}")
        return None


def send_bitcoin_reminder():
    """Envoie un email avec le prix actuel du Bitcoin."""
    price = get_bitcoin_price()

    if price is None:
        send_email("Bitcoin - Erreur de récupération du prix")
        return

    formatted_price = f"{price:,.0f}".replace(",", " ")
    subject = f"Bitcoin = {formatted_price} EUR"
    body = f"Le prix actuel du Bitcoin est de {formatted_price} EUR."

    send_email(subject, body)
