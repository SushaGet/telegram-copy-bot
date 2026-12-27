import os
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

SOURCE_ID = int(os.environ["SOURCE_ID"])
DEST_ID = int(os.environ["DEST_ID"])

async def copy_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if msg and msg.chat_id == SOURCE_ID:
        await msg.copy(chat_id=DEST_ID)

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(MessageHandler(filters.ALL, copy_message))
app.run_polling()
