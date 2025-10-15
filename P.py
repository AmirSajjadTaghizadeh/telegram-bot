from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from flask import Flask, request
import os

TOKEN = os.getenv("BOT_TOKEN")  # Token رو از متغیر محیطی می‌گیریم
URL = os.getenv("BOT_URL")      # آدرس سایت (که Render بهت می‌ده)

app = Flask(__name__)

# ساخت ربات
application = ApplicationBuilder().token(TOKEN).updater(None).build()

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ ربات روی Render فعاله!")

application.add_handler(CommandHandler("start", start))

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    data = request.get_json(force=True)
    application.update_queue.put_nowait(data)
    return "ok"

@app.route("/")
def index():
    return "Bot is running!"

if __name__ == "__main__":
    # تنظیم webhook هنگام راه‌اندازی
    from telegram import Bot
    bot = Bot(TOKEN)
    bot.delete_webhook()
    bot.set_webhook(f"{URL}/{TOKEN}")
    app.run(host="0.0.0.0", port=10000)
