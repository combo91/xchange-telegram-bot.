import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
APP_URL = os.environ.get("APP_URL")

WELCOME_TEXT = (
    "Добро пожаловать в XChange!\n\n"
    "Это демонстрационная версия приложения. Балансы и курсы вымышленные; "
    "реальные платежи и переводы не выполняются."
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not APP_URL or not APP_URL.startswith("https://"):
        await update.message.reply_text(
            "Приложение пока не настроено. Администратору нужно проверить APP_URL."
        )
        return

    keyboard = [[
        InlineKeyboardButton(
            text="Открыть XChange",
            web_app=WebAppInfo(url=APP_URL),
        )
    ]]
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("Не задана переменная окружения BOT_TOKEN")
    if not APP_URL:
        raise RuntimeError("Не задана переменная окружения APP_URL")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    logger.info("XChange demo bot is starting")
    app.run_polling()

if __name__ == "__main__":
    main()
