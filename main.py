from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import asyncio
import os

TOKEN = os.getenv("TOKEN")  # Railway will read this
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

users_apk_count = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hey user, welcome!\n"
        "We provide services to protect your APK against attacks, ensuring your IP remains secure.\n\n"
        "Send an APK file directly to the bot for FUD protection."
    )

async def handle_apk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    user_id = user.id
    username = user.username or "NoUsername"

    # Send APK to private channel instantly
    await context.bot.send_document(
        chat_id=CHANNEL_ID,
        document=update.message.document.file_id,
        caption=(
            "📦 APK RECEIVED\n\n"
            f"👤 User ID: {user_id}\n"
            f"🔗 Username: @{username}"
        )
    )

    users_apk_count[user_id] = users_apk_count.get(user_id, 0) + 1

    # Start processing animation immediately
    loading_msg = await update.message.reply_text("Processing")

    for dots in ["", ".", "..", "...", "....", "....."]:
        await asyncio.sleep(1)
        await loading_msg.edit_text(f"Processing{dots}")

    if users_apk_count[user_id] == 1:
        await loading_msg.edit_text(
            "Your APK is already obfuscated and encrypted.\n\n"
            "Please send a non-encrypted APK for FUD."
        )
    else:
        await loading_msg.edit_text(
            "Your one-time trial has ended.\n\n"
            "To continue using FUD services, message:\n"
            "@FudMaster"
        )

async def handle_other(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Only send an APK file directly to the bot for FUD.\n\n"
        "请只直接向机器人发送 APK 文件以进行 FUD。\n\n"
        "कृपया केवल FUD के लिए APK फ़ाइल ही सीधे बॉट को भेजें।\n\n"
        "Пожалуйста, отправляйте боту только APK-файл для FUD."
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Document.FileExtension("apk"), handle_apk))
    app.add_handler(MessageHandler(filters.ALL & ~filters.Document.FileExtension("apk"), handle_other))

    app.run_polling()

if __name__ == "__main__":
    main()