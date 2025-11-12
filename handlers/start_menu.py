from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from database.models import User
from utils.keyboards import get_main_menu_keyboard

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Start buyrug'i - Dark Netflix uslubida menyu"""
    await state.clear()
    
    # Foydalanuvchini yaratish/olish
    User.get_or_create_user(
        user_id=message.from_user.id,
        username=message.from_user.username or message.from_user.first_name
    )
    
    await show_main_menu(message)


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
