import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
import os

# ==========================================
# SOZLAMALAR — BU YERNI TO'LDIRING
# ==========================================
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
GAME_SHORT_NAME = os.getenv("GAME_SHORT_NAME", "surgery_quiz")  # @BotFather da yaratilgan
GAME_URL = os.getenv("GAME_URL", "https://YOUR_DOMAIN_HERE")    # Hosting URL
# ==========================================

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Salom! Men *Xirurgiya Test* botiman! 🏥\n\n"
        "📋 Guruhingizga qo'shing va o'ynashni boshlang!\n\n"
        "📌 Buyruqlar:\n"
        "/play — O'yinni boshlash\n"
        "/help — Yordam",
        parse_mode="Markdown"
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "🎮 *Qanday o'ynash kerak?*\n\n"
        "1️⃣ Guruhga /play yozing\n"
        "2️⃣ *▶️ O'ynash* tugmasini bosing\n"
        "3️⃣ 10 ta savol — har biri 20 soniya\n"
        "4️⃣ Tez javob = ko'proq ball!\n\n"
        "⚡ *Ball tizimi:*\n"
        "🟢 1-7 soniya → 300 ball\n"
        "🟡 8-13 soniya → 200 ball\n"
        "🔴 14-20 soniya → 100 ball\n"
        "❌ Noto'g'ri → 0 ball\n\n"
        "🏆 O'yin tugagach natijalar guruhda e'lon qilinadi!",
        parse_mode="Markdown"
    )


@dp.message(Command("play"))
async def cmd_play(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(
            text="▶️ O'ynash",
            callback_game={}
        )
    ]])
    
    await bot.send_game(
        chat_id=message.chat.id,
        game_short_name=GAME_SHORT_NAME,
        reply_markup=keyboard
    )


@dp.callback_query()
async def handle_callback(callback: CallbackQuery):
    # Faqat o'yin callbacklari
    if callback.game_short_name:
        user_id = callback.from_user.id
        chat_id = callback.message.chat.id
        message_id = callback.message.message_id
        
        # Game URL ga user ma'lumotlarini qo'shamiz
        game_url = (
            f"{GAME_URL}?"
            f"user_id={user_id}&"
            f"chat_id={chat_id}&"
            f"message_id={message_id}"
        )
        
        await callback.answer(url=game_url)


async def main():
    print("🤖 Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
