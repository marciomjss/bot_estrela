import os, time, requests, threading
from flask import Flask

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bot_estrela ligado!"

def mandar(msg, chat_id=None):
    requests.post(f"{URL}/sendMessage", data={"chat_id": chat_id or CHAT_ID, "text": msg})

def escutar():
    offset = 0
    while True:
        try:
            r = requests.get(f"{URL}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=35).json()
            for u in r.get("result", []):
                offset = u["update_id"] + 1
                msg = u.get("message", {})
                texto = msg.get("text", "").strip()
                chat = msg.get("chat", {}).get("id")
                if texto == "/start":
                    mandar("Bot_estrela ligado! ⭐ Vou mandar ESTRELA / POÇO / MEIO e esperar seu SIM / NÃO", chat)
                elif texto.upper() == "SIM":
                    mandar("Beleza! Entendido ✅", chat)
                elif texto.upper() == "NÃO" or texto.upper() == "NAO":
                    mandar("Ok, cancelado.", chat)
                else:
                    mandar(f"Recebi: {texto}", chat)
        except Exception as e:
            print(f"Erro: {e}")
            time.sleep(3)

if __name__ == "__main__":
    threading.Thread(target=escutar, daemon=True).start()
    mandar("Bot_estrela ligado no Render! ⭐ Vou mandar ESTRELA / POÇO / MEIO e esperar seu SIM / NÃO")
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
