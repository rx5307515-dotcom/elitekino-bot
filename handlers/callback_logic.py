from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from database.models import Movie, User
from database.review_manager import ReviewManager
from handlers.user_handlers import UserStates
from handlers.start_menu import show_main_menu
from utils.keyboards import (
    get_movie_actions_keyboard,
    get_rating_keyboard,
    get_genre_keyboard,
    get_country_keyboard,
    get_movie_list_keyboard,
    get_back_to_menu_keyboard
)
from utils.formatters import format_movie_card, format_reviews_list

router = Router()


@router.callback_query(F.data == "main_menu")
async def callback_main_menu(callback: CallbackQuery, state: FSMContext):
    """Asosiy menyuga qaytish"""
    await state.clear()
    
    welcome_text = """
🎬 <b>Elite Kino Topar Bot'ga xush kelibsiz!</b>

Eng so'nggi, eng mashhur va eng yuqori baholangan O'ZBEK kinolarni toping 👇

━━━━━━━━━━━━━━━━━━━━━━━━
✨ <i>Premium kino platformasi</i>
━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    from utils.keyboards import get_main_menu_keyboard
    await callback.message.edit_text(
        welcome_text,
        parse_mode="HTML",
        reply_markup=get_main_menu_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data == "new_movies")
async def callback_new_movies(callback: CallbackQuery):
    """Yangi qo'shilgan kinolar"""
    movies = Movie.get_latest_movies(10)
    
    if not movies:
        await callback.answer("❌ Hozircha kinolar yo'q", show_alert=True)
        return
    
    await callback.message.edit_text(
        "🆕 <b>Yangi qo'shilgan kinolar:</b>\n\n"
        "Kinoni tanlang:",
        parse_mode="HTML",
        reply_markup=get_movie_list_keyboard(movies, prefix="movie")
    )
    await callback.answer()


@router.callback_query(F.data == "top_movies")
async def callback_top_movies(callback: CallbackQuery):
    """Top reyting kinolar"""
    movies = Movie.get_top_rated_movies(10)
    
    if not movies:
        await callback.answer("❌ Hozircha baholangan kinolar yo'q", show_alert=True)
        return
    
    await callback.message.edit_text(
        "🏆 <b>Top reyting kinolar:</b>\n\n"
        "Kinoni tanlang:",
        parse_mode="HTML",
        reply_markup=get_movie_list_keyboard(movies, prefix="movie")
    )
    await callback.answer()


@router.callback_query(F.data == "by_genre")
async def callback_by_genre(callback: CallbackQuery):
    """Janr bo'yicha tanlash"""
    genres = Movie.get_all_genres()
    
    if not genres:
        await callback.answer("❌ Hozircha janrlar yo'q", show_alert=True)
        return
    
    await callback.message.edit_text(
        "🎭 <b>Janrni tanlang:</b>",
        parse_mode="HTML",
        reply_markup=get_genre_keyboard(genres)
    )
    await callback.answer()


@router.callback_query(F.data == "by_country")
async def callback_by_country(callback: CallbackQuery):
    """Mamlakat bo'yicha tanlash"""
    countries = Movie.get_all_countries()
    
    if not countries:
        await callback.answer("❌ Hozircha mamlakatlar yo'q", show_alert=True)
        return
    
    await callback.message.edit_text(
        "🌍 <b>Mamlakatni tanlang:</b>",
        parse_mode="HTML",
        reply_markup=get_country_keyboard(countries)
    )
    await callback.answer()


@router.callback_query(F.data == "search_by_code")
async def callback_search_by_code(callback: CallbackQuery, state: FSMContext):
    """Kod orqali qidirish"""
    await state.set_state(UserStates.waiting_for_code)
    
    await callback.message.edit_text(
        "🔢 <b>Kino kodini kiriting:</b>\n\n"
        "Kod 1-4 xonali raqamdan iborat.\n"
        "<i>(Masalan: 1234)</i>",
        parse_mode="HTML",
        reply_markup=get_back_to_menu_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data.startswith("genre:"))
async def callback_genre_movies(callback: CallbackQuery):
    """Janr bo'yicha kinolar"""
    genre = callback.data.split(":", 1)[1]
    movies = Movie.get_movies_by_genre(genre, 10)
    
    if not movies:
        await callback.answer(f"❌ {genre} janrida kinolar yo'q", show_alert=True)
        return
    
    await callback.message.edit_text(
        f"🎭 <b>{genre} janridagi kinolar:</b>\n\n"
        "Kinoni tanlang:",
        parse_mode="HTML",
        reply_markup=get_movie_list_keyboard(movies, prefix="movie")
    )
    await callback.answer()


@router.callback_query(F.data.startswith("country:"))
async def callback_country_movies(callback: CallbackQuery):
    """Mamlakat bo'yicha kinolar"""
    country = callback.data.split(":", 1)[1]
    movies = Movie.get_movies_by_country(country, 10)
    
    if not movies:
        await callback.answer(f"❌ {country} mamlakatidan kinolar yo'q", show_alert=True)
        return
    
    await callback.message.edit_text(
        f"🌍 <b>{country} mamlakatidan kinolar:</b>\n\n"
        "Kinoni tanlang:",
        parse_mode="HTML",
        reply_markup=get_movie_list_keyboard(movies, prefix="movie")
    )
    await callback.answer()


@router.callback_query(F.data.startswith("movie:"))
async def callback_show_movie(callback: CallbackQuery):
    """Kinoni ko'rsatish"""
    movie_code = callback.data.split(":", 1)[1]
    movie = Movie.get_movie_by_code(movie_code)
    
    if not movie:
        await callback.answer("❌ Kino topilmadi", show_alert=True)
        return
    
    await callback.message.delete()
    
    # Videoni yuborish
    await callback.message.answer_video(
        video=movie['video_file_id'],
        caption=format_movie_card(movie),
        parse_mode="HTML",
        reply_markup=get_movie_actions_keyboard(movie['code'])
    )
    await callback.answer()


@router.callback_query(F.data == "random_movie")
async def callback_random_movie(callback: CallbackQuery):
    """Tasodifiy kino"""
    movie = Movie.get_random_movie()
    
    if not movie:
        await callback.answer("❌ Kinolar topilmadi", show_alert=True)
        return
    
    await callback.message.delete()
    
    await callback.message.answer_video(
        video=movie['video_file_id'],
        caption=format_movie_card(movie),
        parse_mode="HTML",
        reply_markup=get_movie_actions_keyboard(movie['code'])
    )
    await callback.answer()


@router.callback_query(F.data.startswith("similar:"))
async def callback_similar_movies(callback: CallbackQuery):
    """O'xshash kinolar"""
    movie_code = callback.data.split(":", 1)[1]
    movie = Movie.get_movie_by_code(movie_code)
    
    if not movie:
        await callback.answer("❌ Kino topilmadi", show_alert=True)
        return
    
    # Xuddi shu janrdagi kinolarni topish
    similar_movies = Movie.get_movies_by_genre(movie['genre'], 10)
    # Joriy kinoni olib tashlash
    similar_movies = [m for m in similar_movies if m['code'] != movie_code]
    
    if not similar_movies:
        await callback.answer("❌ O'xshash kinolar topilmadi", show_alert=True)
        return
    
    await callback.message.edit_caption(
        caption=f"🎥 <b>'{movie['name']}' kinoga o'xshash kinolar:</b>\n\n"
                "Kinoni tanlang:",
        parse_mode="HTML",
        reply_markup=get_movie_list_keyboard(similar_movies, prefix="movie")
    )
    await callback.answer()


@router.callback_query(F.data.startswith("save_movie:"))
async def callback_save_movie(callback: CallbackQuery):
    """Kinoni saqlash"""
    movie_code = callback.data.split(":", 1)[1]
    
    # Foydalanuvchini yaratish/olish
    User.get_or_create_user(
        user_id=callback.from_user.id,
        username=callback.from_user.username or callback.from_user.first_name
    )
    
    # Kinoni saqlash
    User.save_movie(callback.from_user.id, movie_code)
    
    await callback.answer("✅ Kino saqlandi! 💾", show_alert=True)


@router.callback_query(F.data.startswith("rate_movie:"))
async def callback_rate_movie(callback: CallbackQuery):
    """Baholash oynasini ochish"""
    movie_code = callback.data.split(":", 1)[1]
    
    await callback.message.edit_caption(
        caption="⭐ <b>Baholang (1-10):</b>",
        parse_mode="HTML",
        reply_markup=get_rating_keyboard(movie_code)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("rating:"))
async def callback_submit_rating(callback: CallbackQuery):
    """Bahoni qabul qilish"""
    parts = callback.data.split(":")
    movie_code = parts[1]
    rating = int(parts[2])
    
    # Bahoni saqlash
    ReviewManager.add_review(
        movie_code=movie_code,
        user_id=callback.from_user.id,
        username=callback.from_user.username or callback.from_user.first_name,
        rating=rating
    )
    
    await callback.answer(f"⭐ Baho qabul qilindi: {rating}/10", show_alert=True)
    
    # Yangilangan kinoni ko'rsatish
    movie = Movie.get_movie_by_code(movie_code)
    if movie:
        await callback.message.edit_caption(
            caption=format_movie_card(movie),
            parse_mode="HTML",
            reply_markup=get_movie_actions_keyboard(movie['code'])
        )


@router.callback_query(F.data.startswith("write_review:"))
async def callback_write_review(callback: CallbackQuery, state: FSMContext):
    """Fikr yozish jarayonini boshlash"""
    movie_code = callback.data.split(":", 1)[1]
    
    await state.set_state(UserStates.waiting_for_review_text)
    await state.update_data(movie_code=movie_code)
    
    await callback.message.answer(
        "💬 <b>Fikringizni yozing:</b>\n\n"
        "Kino haqidagi fikringizni matn ko'rinishida yuboring.",
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data.startswith("view_reviews:"))
async def callback_view_reviews(callback: CallbackQuery):
    """Fikrlarni ko'rsatish"""
    movie_code = callback.data.split(":", 1)[1]
    
    reviews = ReviewManager.get_reviews_by_movie(movie_code)
    reviews_text = format_reviews_list(reviews)
    
    movie = Movie.get_movie_by_code(movie_code)
    movie_name = movie['name'] if movie else "Kino"
    
    await callback.message.answer(
        f"🎬 <b>{movie_name}</b>\n\n{reviews_text}",
        parse_mode="HTML",
        reply_markup=get_back_to_menu_keyboard()
    )
    await callback.answer()
