from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
    ConversationHandler
)

import datetime
import os
from dotenv import load_dotenv


# Завантажуємо змінні з .env
load_dotenv()

# Беремо токен ЗМІННОЇ СЕРЕДОВИЩА
TOKEN = os.getenv("HOLIDAY_BOT_TOKEN")

# База свят
HOLIDAYS = {
    "01-01": "Новый год",
    "01-07": "Рождество (православное)",
    "02-14": "День святого Валентина",
    "03-08": "Международный женский день",
    "12-25": "Рождество (католическое)"
}

ASK_MONTH = 1


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Команды:\n"
        "/holiday — праздник сегодня\n"
        "/month — праздники по месяцу"
    )


async def holiday(update: Update, context: ContextTypes.DEFAULT_TYPE):
    today = datetime.date.today()
    key = today.strftime("%m-%d")
    name = HOLIDAYS.get(key, "Сегодня нет праздников")
    await update.message.reply_text(f"Сегодня: {name}")


async def month(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Введи номер месяца (1–12):")
    return ASK_MONTH


async def month_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if not text.isdigit() or not (1 <= int(text) <= 12):
        await update.message.reply_text("Введите правильный номер месяца (1–12):")
        return ASK_MONTH

    month_num = int(text)
    month_str = f"{month_num:02d}"

    found = []
    for date_str, name in HOLIDAYS.items():
        if date_str.startswith(month_str):
            found.append(f"{date_str}: {name}")

    if found:
        message = "Праздники в этом месяце:\n\n" + "\n".join(found)
    else:
        message = "В этом месяце нет праздников."

    await update.message.reply_text(message)
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Отменено.")
    return ConversationHandler.END


def main():
    if not TOKEN:
        raise ValueError("❌ HOLIDAY_BOT_TOKEN не знайдений. Перевір .env")

    app = ApplicationBuilder().token(TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("month", month)],
        states={
            ASK_MONTH: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, month_answer)
            ]
        },
        fallbacks=[CommandHandler("cancel", cancel)]
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("holiday", holiday))
    app.add_handler(conv)

    print("✅ Бот свят запущено!")
    app.run_polling()


if __name__ == "__main__":
    main()

