from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import aiohttp
import asyncio
import os
import json
import sqlite3
from datetime import datetime

app = Flask(__name__, static_folder='.')
CORS(app)

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

# ==========================================
# DATABASE SETUP
# ==========================================
def init_db():
    conn = sqlite3.connect('scores.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        chat_id INTEGER,
        score INTEGER,
        timestamp TEXT
    )''')
    conn.commit()
    conn.close()

init_db()


# ==========================================
# SCORE SUBMISSION ENDPOINT
# ==========================================
@app.route('/submit_score', methods=['POST'])
def submit_score():
    data = request.json
    user_id = data.get('user_id')
    chat_id = data.get('chat_id')
    message_id = data.get('message_id')
    score = data.get('score', 0)

    if not all([user_id, chat_id, message_id]):
        return jsonify({"error": "Missing params"}), 400

    # DB ga saqlash
    conn = sqlite3.connect('scores.db')
    c = conn.cursor()
    
    # Eng yuqori natijani tekshir
    c.execute('SELECT score FROM scores WHERE user_id=? AND chat_id=?', (user_id, chat_id))
    row = c.fetchone()
    
    force_update = False
    if row is None or score > row[0]:
        if row is None:
            c.execute('INSERT INTO scores (user_id, chat_id, score, timestamp) VALUES (?,?,?,?)',
                     (user_id, chat_id, score, datetime.now().isoformat()))
        else:
            c.execute('UPDATE scores SET score=?, timestamp=? WHERE user_id=? AND chat_id=?',
                     (score, datetime.now().isoformat(), user_id, chat_id))
        conn.commit()
        force_update = True
    conn.close()

    # Telegram ga setGameScore yuborish
    if force_update:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(set_game_score(user_id, score, chat_id, message_id))
        loop.close()

    return jsonify({"ok": True, "new_record": force_update})


async def set_game_score(user_id, score, chat_id, message_id):
    """Telegram ga ball yuborish — guruhda avtomatik e'lon qilinadi"""
    url = f"{TELEGRAM_API}/setGameScore"
    payload = {
        "user_id": user_id,
        "score": max(1, score),  # 0 bo'lsa xato beradi
        "chat_id": chat_id,
        "message_id": message_id,
        "force": True
    }
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload) as resp:
                result = await resp.json()
                print(f"setGameScore result: {result}")
    except Exception as e:
        print(f"setGameScore error: {e}")


# ==========================================
# STATIC FILES (game.html, questions.json)
# ==========================================
@app.route('/')
def index():
    return send_from_directory('.', 'game.html')

@app.route('/questions.json')
def questions():
    return send_from_directory('.', 'questions.json')

@app.route('/health')
def health():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
