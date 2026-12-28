import asyncio
import os

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (Application, CallbackQueryHandler, CommandHandler,
                          ContextTypes, MessageHandler, filters)

import checker

load_dotenv()
BUTTON = InlineKeyboardMarkup([[InlineKeyboardButton("This is wrong", callback_data="wrong")]])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Forward me a post and I will look for fact-checks. "
        "Please do not send private information."
    )


async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    text = checker.clean(message.text or message.caption or "")
    if not text:
        await message.reply_text("Please send the words of the post.")
        return
    try:
        claim = await asyncio.to_thread(checker.extract_claim, text)
        claims = await asyncio.to_thread(checker.search, claim)
    except Exception:
        await message.reply_text("I could not check this right now. Please try again later.")
        return
    sent = await message.reply_text(checker.format_reply(claims)[:4000], reply_markup=BUTTON)
    context.chat_data[sent.message_id] = claim


async def wrong(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    claim = context.chat_data.pop(query.message.message_id, None)
    if claim:
        checker.save_for_review(claim)
    await query.answer("Saved for review." if claim else "Already saved or expired.")


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token or not os.getenv("GOOGLE_API_KEY"):
        raise SystemExit("Add TELEGRAM_BOT_TOKEN and GOOGLE_API_KEY to your .env file.")
    app = Application.builder().token(token).build()
    private = filters.ChatType.PRIVATE
    app.add_handler(CommandHandler("start", start, filters=private))
    app.add_handler(CallbackQueryHandler(wrong, pattern="^wrong$"))
    app.add_handler(MessageHandler(
        private & filters.UpdateType.MESSAGE & ~filters.COMMAND, check))
    app.run_polling()


if __name__ == "__main__":
    main()
