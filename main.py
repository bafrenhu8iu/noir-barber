
import os
import urllib.request
import urllib.parse

from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def script():
    return send_from_directory(".", "script.js")


@app.route("/api/order", methods=["POST"])
def create_order():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    phone = data.get("phone", "").strip()
    service = data.get("service", "").strip()

    if not name or not phone or not service:
        return jsonify({"success": False, "error": "Заполни все поля"}), 400

    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        return jsonify({"success": False, "error": "Не настроен Telegram"}), 500

    message = (
        "НОВАЯ ЗАПИСЬ — NOIR BARBER\n\n"
        f"Имя: {name}\n"
        f"Телефон: {phone}\n"
        f"Услуга: {service}"
    )

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode()

    try:
        req = urllib.request.Request(url, data=payload)
        urllib.request.urlopen(req, timeout=15)
        return jsonify({"success": True})
    except Exception:
        return jsonify({"success": False, "error": "Ошибка отправки в Telegram"}), 502


if __name__ == "__main__":
    app.run(debug=True)
