import os
import sys
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv

# .env fayldan BOT_TOKEN olish
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Kanal linkini shu yerga yozing
CHANNEL_LINK = "https://t.me/+q8AFS5RaRJphNThi"

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()


# /start komandasi
@dp.message(lambda msg: msg.text == "/start")
async def cmd_start(message: Message):
    username = message.from_user.username
    if username:
        user_text = f"@{username}"
    else:
        user_text = message.from_user.full_name

    await message.answer(
        f"👋 Assalomu aleykum {user_text}\n\n"
        f"Hamma kinolarni tomosha qilish uchun quyidagi ssilka orqali kanalimizga obuna bo'ling...☺️👇\n"
        f"👉 {CHANNEL_LINK}"
    )


# Asosiy funksiya
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
