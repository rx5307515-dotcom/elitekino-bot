from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from database.models import User
from utils.keyboards import get_main_menu_keyboard
import logging

router = Router()
logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Start buyrug'i - Dark Netflix uslubida menyu"""
    try:
        logger.info(f"📨 /start buyrug'i qabul qilindi. User ID: {message.from_user.id}")
        await state.clear()
        
        # Foydalanuvchini yaratish/olish
        user = User.get_or_create_user(
            user_id=message.from_user.id,
            username=message.from_user.username or message.from_user.first_name
        )
        logger.info(f"✅ Foydalanuvchi yaratildi/topildi: {user}")
        
        await show_main_menu(message)
        logger.info(f"✅ Asosiy menyu yuborildi")
    except Exception as e:
        logger.error(f"❌ /start xatosi: {e}", exc_info=True)
        await message.answer("❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")


async def show_main_menu(message: Message):
    """Asosiy menyuni ko'rsatish"""
    welcome_text = """
🎬 <b>Elite Kino Topar Bot'ga xush kelibsiz!</b>

Eng so'nggi, eng mashhur va eng yuqori baholangan O'ZBEK kinolarni toping 👇

━━━━━━━━━━━━━━━━━━━━━━━━
✨ <i>Premium kino platformasi</i>
━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    await message.answer(
        welcome_text,
        parse_mode="HTML",
        reply_markup=get_main_menu_keyboard()
    )
