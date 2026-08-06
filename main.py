from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🇹🇷 Merhaba! ZeynGuard aktif.\n\n"
        "Komutlar:\n"
        "/start - Botu başlat\n"
        "/id - Kimlik bilgilerini göster"
    )

async def id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Chat ID: {update.effective_chat.id}\n"
        f"Kullanıcı ID: {update.effective_user.id}"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("id", id))

print("Bot çalışıyor...") 
app.run_polling()
