from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio
import logging

# ================== تنظیمات ==================
TOKEN = "توکن_بات_اینجا"          # ← اینجا توکن BotFather رو بذار
ADMIN_ID = 123456789               # ← آیدی عددی خودت (با @userinfobot بگیر)
CHANNEL_ID = None                  # اگر می‌خوای به چنل هم بره: "@yourchannel" иначе None
# ============================================

bot = Bot(token=TOKEN, parse_mode="HTML")
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("✅ بات هیدن چت فعاله!\nهر پیامی بفرستی ناشناس به من می‌رسه.")

@dp.message()
async def handle_anon(message: types.Message):
    if message.chat.type == "private":
        try:
            text = "📨 <b>پیام ناشناس جدید:</b>\n\n"
            
            if message.text:
                await bot.send_message(ADMIN_ID, text + message.text)
            else:
                await message.copy_to(ADMIN_ID, caption=text)
            
            if CHANNEL_ID:
                await message.copy_to(CHANNEL_ID, caption="📨 پیام ناشناس")
            
            await message.reply("✅ پیامت ناشناس ارسال شد!")
        except Exception:
            await message.reply("خطا در ارسال! دوباره امتحان کن.")

async def main():
    logging.basicConfig(level=logging.INFO)
    print("✅ بات شروع شد...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
