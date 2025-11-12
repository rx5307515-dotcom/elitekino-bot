from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.models import Movie
from utils.config import ADMIN_ID
from utils.keyboards import get_back_to_menu_keyboard

router = Router()

class AddMovieStates(StatesGroup):
    """Kino qo'shish jarayoni holatlari"""
    waiting_for_video = State()
    waiting_for_name = State()
    waiting_for_year = State()
    waiting_for_genre = State()
    waiting_for_country = State()
    waiting_for_actors = State()
    waiting_for_description = State()
    waiting_for_rating = State()
    waiting_for_code = State()


@router.message(F.video)
async def handle_video_upload(message: Message, state: FSMContext):
    """Admin .mp4 fayl yuborsa - avtomatik dialog boshlash"""
    
    # Faqat admin fayl yuklashi mumkin
    if message.from_user.id != ADMIN_ID:
        await message.answer(
            "❌ <b>Xatolik!</b>\n\nFaqat admin yangi film qo'sha oladi.",
            parse_mode="HTML"
        )
        return
    
    # Video file_id ni saqlash
    await state.update_data(video_file_id=message.video.file_id)
    await state.set_state(AddMovieStates.waiting_for_name)
    
    await message.answer(
        "🎬 <b>Yangi kino qo'shish jarayoni boshlandi!</b>\n\n"
        "📝 <b>Kino nomini kiriting:</b>",
        parse_mode="HTML"
    )


@router.message(AddMovieStates.waiting_for_name)
async def process_movie_name(message: Message, state: FSMContext):
    """Kino nomini qabul qilish"""
    await state.update_data(name=message.text)
    await state.set_state(AddMovieStates.waiting_for_year)
    
    await message.answer(
        "🗓 <b>Kino yilini kiriting:</b>\n"
        "<i>(Masalan: 2024)</i>",
        parse_mode="HTML"
    )


@router.message(AddMovieStates.waiting_for_year)
async def process_movie_year(message: Message, state: FSMContext):
    """Kino yilini qabul qilish"""
    try:
        year = int(message.text)
        if year < 1900 or year > 2100:
            raise ValueError
        
        await state.update_data(year=year)
        await state.set_state(AddMovieStates.waiting_for_genre)
        
        await message.answer(
            "🎭 <b>Kino janrini kiriting:</b>\n"
            "<i>(Masalan: Drama, Komediya, Triller)</i>",
            parse_mode="HTML"
        )
    except ValueError:
        await message.answer(
            "❌ <b>Xato!</b> Iltimos, to'g'ri yilni kiriting.\n"
            "<i>(Masalan: 2024)</i>",
            parse_mode="HTML"
        )


@router.message(AddMovieStates.waiting_for_genre)
async def process_movie_genre(message: Message, state: FSMContext):
    """Kino janrini qabul qilish"""
    await state.update_data(genre=message.text)
    await state.set_state(AddMovieStates.waiting_for_country)
    
    await message.answer(
        "🌍 <b>Kino davlatini kiriting:</b>\n"
        "<i>(Masalan: O'zbekiston, AQSH, Rossiya)</i>",
        parse_mode="HTML"
    )


@router.message(AddMovieStates.waiting_for_country)
async def process_movie_country(message: Message, state: FSMContext):
    """Kino davlatini qabul qilish"""
    await state.update_data(country=message.text)
    await state.set_state(AddMovieStates.waiting_for_actors)
    
    await message.answer(
        "👤 <b>Kino aktyorlarini kiriting:</b>\n"
        "<i>(Masalan: Shahzoda Matchanova, Shukur Burkhonov)</i>",
        parse_mode="HTML"
    )


@router.message(AddMovieStates.waiting_for_actors)
async def process_movie_actors(message: Message, state: FSMContext):
    """Kino aktyorlarini qabul qilish"""
    await state.update_data(actors=message.text)
    await state.set_state(AddMovieStates.waiting_for_description)
    
    await message.answer(
        "🧩 <b>Kino tavsifini kiriting:</b>\n"
        "<i>(Qisqacha syujet yoki annotatsiya)</i>",
        parse_mode="HTML"
    )


@router.message(AddMovieStates.waiting_for_description)
async def process_movie_description(message: Message, state: FSMContext):
    """Kino tavsifini qabul qilish"""
    await state.update_data(description=message.text)
    await state.set_state(AddMovieStates.waiting_for_rating)
    
    await message.answer(
        "⭐ <b>Boshlang'ich reytingni kiriting (1-10):</b>\n"
        "<i>(Masalan: 8.5)</i>",
        parse_mode="HTML"
    )


@router.message(AddMovieStates.waiting_for_rating)
async def process_movie_rating(message: Message, state: FSMContext):
    """Kino reytingini qabul qilish"""
    try:
        rating = float(message.text)
        if rating < 1 or rating > 10:
            raise ValueError
        
        await state.update_data(rating=rating)
        await state.set_state(AddMovieStates.waiting_for_code)
        
        await message.answer(
            "🔢 <b>Kino kodini kiriting (1-4 xonali unikal raqam):</b>\n"
            "<i>(Masalan: 1234)</i>",
            parse_mode="HTML"
        )
    except ValueError:
        await message.answer(
            "❌ <b>Xato!</b> Iltimos, 1 dan 10 gacha raqam kiriting.\n"
            "<i>(Masalan: 8.5)</i>",
            parse_mode="HTML"
        )


@router.message(AddMovieStates.waiting_for_code)
async def process_movie_code(message: Message, state: FSMContext):
    """Kino kodini qabul qilish va kinoni saqlash"""
    code = message.text.strip()
    
    # Kod formatini tekshirish
    if not code.isdigit() or len(code) < 1 or len(code) > 4:
        await message.answer(
            "❌ <b>Xato!</b> Kod 1-4 xonali raqam bo'lishi kerak.\n"
            "<i>(Masalan: 1234)</i>",
            parse_mode="HTML"
        )
        return
    
    # Kodning unikal ekanligini tekshirish
    existing_movie = Movie.get_movie_by_code(code)
    if existing_movie:
        await message.answer(
            f"❌ <b>Xato!</b> Bu kod allaqachon ishlatilgan.\n"
            f"Boshqa kod kiriting.",
            parse_mode="HTML"
        )
        return
    
    # Barcha ma'lumotlarni olish
    data = await state.get_data()
    
    try:
        # Kinoni bazaga qo'shish
        Movie.add_movie(
            name=data['name'],
            year=data['year'],
            country=data['country'],
            genre=data['genre'],
            actors=data['actors'],
            description=data['description'],
            rating=data['rating'],
            code=code,
            video_file_id=data['video_file_id']
        )
        
        await message.answer(
            "✅ <b>Kino muvaffaqiyatli qo'shildi!</b>\n\n"
            f"🎬 <b>Nom:</b> {data['name']}\n"
            f"🗓 <b>Yil:</b> {data['year']}\n"
            f"🎭 <b>Janr:</b> {data['genre']}\n"
            f"🌍 <b>Davlat:</b> {data['country']}\n"
            f"⭐ <b>Reyting:</b> {data['rating']}/10\n"
            f"🔢 <b>Kod:</b> <code>{code}</code>",
            parse_mode="HTML",
            reply_markup=get_back_to_menu_keyboard()
        )
        
        # State'ni tozalash
        await state.clear()
        
    except Exception as e:
        await message.answer(
            f"❌ <b>Xatolik yuz berdi:</b>\n{str(e)}\n\n"
            "Iltimos, qaytadan urinib ko'ring.",
            parse_mode="HTML"
        )
        await state.clear()
