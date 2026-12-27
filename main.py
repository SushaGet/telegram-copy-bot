
import os
import re
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

SOURCE_ID = int(os.environ["SOURCE_ID"])
DEST_ID = int(os.environ["DEST_ID"])

def increase_prices(text):
    def replace(match):
        price = int(match.group(1))
        return "ACT " + str(price + 1000)

    return re.sub(r'\bACT\s+(\d+)\b', replace, text, flags=re.IGNORECASE)

async def copy_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message

    if not msg or msg.chat_id != SOURCE_ID:
        return

    if msg.text:
        await context.bot.send_message(
            chat_id=DEST_ID,
            text=increase_prices(msg.text)
        )
    elif msg.caption:
        await msg.copy(
            chat_id=DEST_ID,
            caption=increase_prices(msg.caption)
        )
    else:
        await msg.copy(chat_id=DEST_ID)

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(MessageHandler(filters.ALL, copy_message))
app.run_polling()

