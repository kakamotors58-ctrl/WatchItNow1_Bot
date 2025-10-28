import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import re

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Bot token
TOKEN = '7587446693:AAHtPGHQ12wA7QMchsJFBQ2_Iz6QFOmswxg'

# /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! Send me a link, and I'll try to share the video.")

# Message handler
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    url_pattern = r'(https?://[^\s]+)'
    urls = re.findall(url_pattern, text)

    if urls:
        for url in urls:
            if any(ext in url for ext in ['.mp4', 'youtube.com', 'youtu.be', 'vimeo.com']):
                await update.message.reply_text(f"Video link: {url}")
            else:
                await update.message.reply_text("Link detected, but not a video.")
    else:
        await update.message.reply_text("No link detected.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __WatchItNow1_Bot__ == '__main__':
    main()