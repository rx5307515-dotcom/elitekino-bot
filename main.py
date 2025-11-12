import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from database.db import init_db
from utils.config import BOT_TOKEN
from handlers import start_menu, user_handlers, callback_logic, admin_autoadd

# Logging sozlash
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """Bot'ni ishga tushirish"""
    
    # Database'ni initsializatsiya qilish
    logger.info("🔧 Database initsializatsiya qilinmoqda...")
    try:
        init_db()
    except Exception as e:
        logger.error(f"❌ Database xatosi: {e}")
        return
    
    # Bot va Dispatcher yaratish
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    
    # Router'larni ro'yxatdan o'tkazish
    dp.include_router(start_menu.router)
    dp.include_router(admin_autoadd.router)
    dp.include_router(callback_logic.router)
    dp.include_router(user_handlers.router)
    
    # Bot'ni ishga tushirish
    logger.info("🚀 Elite Kino Topar Bot ishga tushmoqda...")
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except Exception as e:
        logger.error(f"❌ Bot xatosi: {e}")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("👋 Bot to'xtatildi")
