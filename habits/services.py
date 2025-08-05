import requests
from config.settings import TELEGRAM_URL, TG_TOKEN


def send_telegram_message(chat_id, message):
    """
    Sends message to Telegram
    """
    params = {"text": message, "chat_id": chat_id}
    url = f"{TELEGRAM_URL}{TG_TOKEN}/sendMessage"
    print(url)
    requests.get(url, params=params)
