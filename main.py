import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters, CallbackQueryHandler

TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise RuntimeError("Please set TOKEN environment variable")

# Simple in-memory user language selection
USER_LANG = {}

def kb_for_lang(lang):
    if lang == "fa":
        buttons = [
            [InlineKeyboardButton("🔍 تحلیل توکن", callback_data="analyze")],
            [InlineKeyboardButton("💼 تحلیل پرتفوی", callback_data="wallet")],
            [InlineKeyboardButton("🌐 تغییر زبان / Change Language", callback_data="change_lang")],
        ]
    else:
        buttons = [
            [InlineKeyboardButton("🔍 Token Analysis", callback_data="analyze")],
            [InlineKeyboardButton("💼 Wallet Analysis", callback_data="wallet")],
            [InlineKeyboardButton("🌐 تغییر زبان / Change Language", callback_data="change_lang")],
        ]
    return InlineKeyboardMarkup(buttons)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    # default language fa if not set
    lang = USER_LANG.get(user_id, "fa")
    if lang == "fa":
        text = "👋 سلام! خوش اومدی به ربات تحلیل‌گر دکس دانیال.\n\nبرای شروع روی دکمه «🔍 تحلیل توکن» بزن یا آدرس/اسم توکن رو ارسال کن."
    else:
        text = "👋 Welcome to Dex Danial token analyzer.\n\nPress 🔍 Token Analysis or send a token address/name to start."
    await update.message.reply_text(text, reply_markup=kb_for_lang(lang))

async def button_router(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    lang = USER_LANG.get(user_id, "fa")
    if query.data == "change_lang":
        # toggle
        USER_LANG[user_id] = "en" if lang == "fa" else "fa"
        new_lang = USER_LANG[user_id]
        if new_lang == "fa":
            await query.edit_message_text("زبان به فارسی تغییر کرد.", reply_markup=kb_for_lang("fa"))
        else:
            await query.edit_message_text("Language changed to English.", reply_markup=kb_for_lang("en"))
    elif query.data == "analyze":
        if lang == "fa":
            await query.edit_message_text("🧾 لطفاً آدرس کانترکت یا اسم توکن را ارسال کنید:")
        else:
            await query.edit_message_text("🧾 Please send the token contract address or name:")
        context.user_data["expecting"] = "analyze"
    elif query.data == "wallet":
        if lang == "fa":
            await query.edit_message_text("💼 لطفاً آدرس کیف پول (wallet) را ارسال کنید:")
        else:
            await query.edit_message_text("💼 Please send the wallet address:")
        context.user_data["expecting"] = "wallet"

async def analyze_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()
    # language
    lang = USER_LANG.get(user_id, "fa")
    expecting = context.user_data.get("expecting")
    if expecting == "analyze":
        # Placeholder structured report
        report = []
        report.append("🔍 Token analysis: {}".format(text))
        report.append("🔐 Contract security: 7/10 (placeholder)")
        report.append("📱 Social: Twitter 12K, Telegram active (placeholder)")
        report.append("💧 Liquidity: 45K USDT (placeholder) — Locked: unknown (placeholder)")
        report.append("📊 Order Book: buyer/seller balance — (placeholder)")
        report.append("🐋 Top holders: Top 20 checked — (placeholder)")
        report.append("📉 Chart 1h: (not included in placeholder)")
        report.append("🧠 Score: 38 / 60 (placeholder)")
        out = "\n\n".join(report)
        await update.message.reply_text(out)
    elif expecting == "wallet":
        await update.message.reply_text("💼 Portfolio analysis for: {}\n\n(Placeholder) Approx. value: 1,234 USDT\nTokens: ...".format(text))
    else:
        await update.message.reply_text("Use the bot menu or /start to begin.")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Unknown command. Use /start.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_router))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, analyze_message))
    app.add_handler(MessageHandler(filters.COMMAND, unknown))
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
