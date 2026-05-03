# 🏥 Xirurgiya Quiz Bot — O'rnatish Qo'llanmasi

## 📁 Fayllar ro'yxati
```
├── bot.py           ← Telegram bot
├── server.py        ← Web server (natijalarni saqlaydi)
├── game.html        ← O'yin interfeysi
├── questions.json   ← 380 ta savol
├── requirements.txt ← Kutubxonalar
└── Procfile         ← Railway uchun
```

---

## 🔧 1-QADAM: Bot token olish

1. Telegramda **@BotFather** ni oching
2. `/newbot` yozing
3. Bot nomini kiriting (masalan: `Xirurgiya Quiz`)
4. Username kiriting (masalan: `xirurgiya_quiz_bot`)
5. **TOKEN** ni nusxa oling — bu sizning `BOT_TOKEN` ingiz

---

## 🎮 2-QADAM: O'yin yaratish (@BotFather)

1. @BotFather ga `/newgame` yozing
2. Botingizni tanlang
3. O'yin nomini kiriting: `Xirurgiya Quiz`
4. **Short name** kiriting: `surgery_quiz` (bu muhim!)
5. Tavsif va rasm kiriting

---

## 🚀 3-QADAM: Railway.app ga joylash

### 3.1 GitHub repo yarating
1. **github.com** ga boring, yangi repo yarating
2. Barcha fayllarni yuklang (bot.py, server.py, game.html, questions.json, requirements.txt, Procfile)

### 3.2 Railway da deploy
1. **railway.app** ga boring
2. "New Project" → "Deploy from GitHub repo"
3. GitHub repo ni tanlang
4. Deploy tugmachasi bosiladi — biroz kuting

### 3.3 Environment Variables sozlash
Railway dashboard → Settings → Environment:
```
BOT_TOKEN = 123456:ABCdef...  (BotFather dan olgan token)
GAME_SHORT_NAME = surgery_quiz
GAME_URL = https://SIZNING-APP.railway.app
```

### 3.4 Domain olish
Railway → Settings → Networking → Generate Domain
Sizga shunday URL beriladi: `https://xxx.railway.app`

---

## ⚙️ 4-QADAM: game.html ni yangilash

`game.html` faylidagi bu qatorni toping:
```javascript
const SERVER_URL = "https://YOUR_DOMAIN_HERE";
```
Va o'zgartiring:
```javascript
const SERVER_URL = "https://sizning-app.railway.app";
```

---

## ✅ 5-QADAM: Sinab ko'rish

1. Botingizni Telegramda toping
2. `/play` yozing
3. "▶️ O'ynash" tugmasini bosing
4. O'yin ochilishi kerak!

---

## 🏆 Guruhda qanday ishlaydi?

1. Botni guruhingizga qo'shing
2. Guruhda `/play` yozing
3. Bot o'yin xabarini tashaydi
4. Har kim "▶️ O'ynash" bosib o'ynaydi
5. O'yin tugagach, Telegram **avtomatik** guruhga top natijalarni e'lon qiladi

---

## ❓ Muammolar bo'lsa

**Bot ishlamayapti:** BOT_TOKEN to'g'ri ekanini tekshiring

**O'yin ochilmayapti:** GAME_URL to'g'ri domain ekanini tekshiring

**Natija e'lon qilinmayapti:** GAME_SHORT_NAME @BotFather da yaratilgan nom bilan bir xil ekanini tekshiring

---

## 📞 Yordam

Har qanday muammo bo'lsa — kod yozgan claude.ai ga savol bering! 😊
