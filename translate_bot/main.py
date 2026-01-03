import os
import telebot
from dotenv import load_dotenv
from deep_translator import GoogleTranslator

# завантажуємо .env
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN не знайдено в .env")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привіт! Я бот-перекладач 🌍\n"
        "Напиши будь-який текст — я перекладу його англійською 🇬🇧"
    )

@bot.message_handler(func=lambda message: True)
def translate(message):
    try:
        translated = GoogleTranslator(
            source="auto",
            target="en"
        ).translate(message.text)

        bot.send_message(message.chat.id, translated)

    except Exception as e:
        bot.send_message(message.chat.id, "❌ Помилка перекладу")

print("Translate bot запущен!")
bot.infinity_polling()

