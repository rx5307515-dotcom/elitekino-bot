from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.models import Movie, User
from database.review_manager import ReviewManager
from utils.keyboards import get_movie_actions_keyboard
from utils.formatters import format_movie_card

router = Router()

class UserStates(StatesGroup):
    """Foydalanuvchi holatlari"""
    waiting_for_code = State()
    waiting_for_review_text = State()


@router.message(F.text)
async def handle_text_messages(message: Message, state: FSMContext):
    """Matn xabarlarni boshqarish"""
    current_state = await state.get_state()
    
    # Agar kod kutilayotgan bo'lsa
    if current_state == UserStates.waiting_for_code.state:
        await handle_code_search(message, state)
        return
    
    # Agar fikr kutilayotgan bo'lsa
    if current_state == UserStates.waiting_for_review_text.state:
        await handle_review_submission(message, state)
        return
    
    # Boshqa matnlar uchun
    await message.answer(
        "ℹ️ Men sizni tushunmadim.\n\n"
        "Iltimos, /start buyrug'ini bosing va menyudan tanlang.",
        parse_mode="HTML"
    )


async def handle_code_search(message: Message, state: FSMContext):
    """Kod orqali kino qidirish"""
    code = message.text.strip()
    
    movie = Movie.get_movie_by_code(code)
    
    if not movie:
        await message.answer(
            f"❌ <b>Kod: {code}</b> bilan kino topilmadi.\n\n"
            "Iltimos, boshqa kod kiriting yoki /start bosing.",
            parse_mode="HTML"
        )
        return
    
    # State'ni tozalash
    await state.clear()
    
    # Avval videoni yuborish
    await message.answer_video(
        video=movie['video_file_id'],
        caption=format_movie_card(movie),
        parse_mode="HTML",
        reply_markup=get_movie_actions_keyboard(movie['code'])
    )


async def handle_review_submission(message: Message, state: FSMContext):
    """Fikr matnini qabul qilish"""
    data = await state.get_data()
    movie_code = data.get('movie_code')
    
    if not movie_code:
        await state.clear()
        await message.answer("❌ Xatolik yuz berdi. Iltimos, /start bosing.")
        return
    
    # Fikrni saqlash
    ReviewManager.add_review(
        movie_code=movie_code,
        user_id=message.from_user.id,
        username=message.from_user.username or message.from_user.first_name,
        text=message.text
    )
    
    await state.clear()
    
    await message.answer(
        "✅ <b>Fikringiz qabul qilindi!</b>\n\n"
        "Rahmat, sizning fikringiz boshqa foydalanuvchilar uchun foydali bo'ladi! 💬",
        parse_mode="HTML"
    )
    
    # Kinoni qayta ko'rsatish
    movie = Movie.get_movie_by_code(movie_code)
    if movie:
        await message.answer_video(
            video=movie['video_file_id'],
            caption=format_movie_card(movie),
            parse_mode="HTML",
            reply_markup=get_movie_actions_keyboard(movie['code'])
        )
