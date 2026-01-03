import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import requests

# 🔹 завантажуємо .env
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привіт! ☀️\n"
        "Напиши назву міста 🌍\n"
        "Наприклад: Київ, Одеса, Львів"
    )


async def get_weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ua"
    )

    response = requests.get(url)

    if response.status_code != 200:
        await update.message.reply_text("❌ Не вдалося знайти місто")
        return

    data = response.json()

    temp = data["main"]["temp"]
    description = data["weather"][0]["description"]

    await update.message.reply_text(
        f"🌤 Погода в місті {city}:\n"
        f"🌡 Температура: {temp}°C\n"
        f"📋 Опис: {description}"
    )


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_weather))

    app.run_polling()


if __name__ == "__main__":
    main()

