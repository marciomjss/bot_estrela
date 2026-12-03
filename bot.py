import os
import telebot
from flask import Flask
from threading import Thread

TOKEN = os.getenv("BOT_TOKEN") or os.getenv("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot_estrela ligado!"

# Guarda a última escolha
escolha = {}

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Bot_estrela ligado! Manda ESTRELA / POÇO / MEIO e eu espero seu SIM / NÃO")

@bot.message_handler(func=lambda m: True)
def responder(m):
    texto = m.text.strip().upper()
    chat_id = m.chat.id

    if texto in ["ESTRELA", "POÇO", "POCO", "MEIO"]:
        escolha[chat_id] = texto
        bot.reply_to(m, f"Você escolheu {texto}. Confirma? Responda SIM ou NÃO")
    
    elif texto == "SIM":
        ultima = escolha.get(chat_id, "sua escolha")
        bot.reply_to(m, f"Confirmado! {ultima} confirmado. Boa sorte! ⭐")
        escolha.pop(chat_id, None)

    elif texto == "NÃO" or texto == "NAO":
        bot.reply_to(m, "Cancelado. Manda de novo quando quiser.")
        escolha.pop(chat_id, None)

    else:
        bot.reply_to(m, "Manda ESTRELA / POÇO / MEIO")

def rodar_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    Thread(target=rodar_bot).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
