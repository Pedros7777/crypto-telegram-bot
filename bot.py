import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Pobieranie ceny Bitcoina z CoinGecko
def get_btc_price():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": "bitcoin", "vs_currencies": "usd"}
    response = requests.get(url, params=params)
    data = response.json()
    return data["bitcoin"]["usd"]

# Komenda /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Witaj! Użyj /btc aby sprawdzić cenę Bitcoina.")

# Komenda /btc
async def btc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = get_btc_price()
    await update.message.reply_text(f"💰 Bitcoin price: ${price} USD")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("❌ Ustaw zmienną środowiskową TELEGRAM_BOT_TOKEN")
        return

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("btc", btc))

    print("🚀 Bot działa...")
    app.run_polling()

if __name__ == "__main__":
    main()
