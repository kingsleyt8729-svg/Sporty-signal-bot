import requests
import time

BOT_TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"
CHAT_ID = "PASTE_YOUR_TELEGRAM_ID_HERE"

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

send_message("🔥 Sporty Signal Bot is LIVE!")

while True:
    send_message("⚽ Signal: OVER 1.5 GOALS (TEST)")
    time.sleep(300)
