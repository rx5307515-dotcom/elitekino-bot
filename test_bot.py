import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from utils.config import BOT_TOKEN

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

async def test_start():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    @dp.message(CommandStart())
    async def cmd_start(message: Message):
        logger.info(f"📨 /start buyrug'i qabul qilindi! User: {message.from_user.id}")
        await message.answer("✅ /start ishlayapti!")
    
    logger.info("🔧 Test bot ishga tushmoqda...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(test_start())
