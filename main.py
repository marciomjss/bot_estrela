import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⭐ Sobre a Estrela", callback_data="sobre")],
        [InlineKeyboardButton("💬 Falar comigo", callback_data="falar")],
        [InlineKeyboardButton("✨ Ajuda", callback_data="ajuda")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Olá! Eu sou a **Estrela** ⭐\n\nEscolha uma opção abaixo:",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "sobre":
        await query.edit_message_text("Eu sou a Estrela ⭐, seu bot de atendimento! Fui criada para te ajudar.")
    elif query.data == "falar":
        await query.edit_message_text("Pode falar! Manda sua mensagem que eu respondo aqui mesmo 💬")
    elif query.data == "ajuda":
        await query.edit_message_text("É só clicar em /start que eu mostro o menu de novo ✨")

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot Estrela rodando...")
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())