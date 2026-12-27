
import os
import re
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

SOURCE_ID = int(os.environ["SOURCE_ID"])
DEST_ID = int(os.environ["DEST_ID"])


def increase_prices(text):
    result = []

    for line in text.splitlines():
        # Цены после ACT
        if re.search(r'\bACT\s+\d+\b', line, re.IGNORECASE):
            line = re.sub(
                r'\bACT\s+(\d+)\b',
                lambda m: "ACT " + str(int(m.group(1)) + 1000),
                line,
                flags=re.IGNORECASE
            )
        else:
            # Цена — последнее число в строке
            line = re.sub(
                r'(\s)(\d{5,})(\s*)$',
                lambda m: m.group(1) + str(int(m.group(2)) + 1000) + m.group(3),
                line
            )

        result.append(line)

    return "\n".join(result)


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


