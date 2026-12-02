import os, time, requests
from flask import Flask
TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
app = Flask(__name__)
@app.route("/")
def home():
    return "Bot_estrela ligado!"
def mandar(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})
if __name__ == "__main__":
    mandar("Bot_estrela ligado no Render! ⭐ Vou mandar ESTRELA / POCO / MEIO e esperar seu SIM / NAO")
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
