from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    """Asosiy menyu klaviaturasi - Dark Netflix uslubida"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🆕 Yangi qo'shilgan", callback_data="new_movies")],
        [InlineKeyboardButton(text="🏆 Top reyting", callback_data="top_movies")],
        [InlineKeyboardButton(text="🎭 Janr bo'yicha", callback_data="by_genre")],
        [InlineKeyboardButton(text="🌍 Mamlakat bo'yicha", callback_data="by_country")],
        [InlineKeyboardButton(text="🔢 Kod orqali kino topish", callback_data="search_by_code")],
    ])
    return keyboard


def get_movie_actions_keyboard(movie_code: str) -> InlineKeyboardMarkup:
    """Kino uchun amal tugmalari"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="💬 Fikr yozish", callback_data=f"write_review:{movie_code}"),
            InlineKeyboardButton(text="👀 Fikrlarni ko'rish", callback_data=f"view_reviews:{movie_code}")
        ],
        [
            InlineKeyboardButton(text="💾 Saqlash", callback_data=f"save_movie:{movie_code}"),
            InlineKeyboardButton(text="⭐ Baholash", callback_data=f"rate_movie:{movie_code}")
        ],
        [
            InlineKeyboardButton(text="🎥 O'xshash kinolar", callback_data=f"similar:{movie_code}"),
            InlineKeyboardButton(text="🎲 Tasodifiy", callback_data="random_movie")
        ],
        [InlineKeyboardButton(text="🔙 Asosiy menyu", callback_data="main_menu")]
    ])
    return keyboard


def get_rating_keyboard(movie_code: str) -> InlineKeyboardMarkup:
    """Baholash klaviaturasi (1-10)"""
    keyboard = []
    
    # 1-5
    row1 = [InlineKeyboardButton(text=str(i), callback_data=f"rating:{movie_code}:{i}") for i in range(1, 6)]
    keyboard.append(row1)
    
    # 6-10
    row2 = [InlineKeyboardButton(text=str(i), callback_data=f"rating:{movie_code}:{i}") for i in range(6, 11)]
    keyboard.append(row2)
    
    # Bekor qilish
    keyboard.append([InlineKeyboardButton(text="❌ Bekor qilish", callback_data=f"movie:{movie_code}")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_genre_keyboard(genres: list) -> InlineKeyboardMarkup:
    """Janrlar klaviaturasi"""
    keyboard = []
    
    for genre in genres:
        keyboard.append([InlineKeyboardButton(text=f"🎭 {genre}", callback_data=f"genre:{genre}")])
    
    keyboard.append([InlineKeyboardButton(text="🔙 Asosiy menyu", callback_data="main_menu")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_country_keyboard(countries: list) -> InlineKeyboardMarkup:
    """Mamlakatlar klaviaturasi"""
    keyboard = []
    
    for country in countries:
        keyboard.append([InlineKeyboardButton(text=f"🌍 {country}", callback_data=f"country:{country}")])
    
    keyboard.append([InlineKeyboardButton(text="🔙 Asosiy menyu", callback_data="main_menu")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Asosiy menyuga qaytish tugmasi"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Asosiy menyu", callback_data="main_menu")]
    ])
    return keyboard


def get_movie_list_keyboard(movies: list, prefix: str = "movie") -> InlineKeyboardMarkup:
    """Kinolar ro'yxati klaviaturasi"""
    keyboard = []
    
    for movie in movies[:10]:  # Maksimal 10 ta kino
        keyboard.append([
            InlineKeyboardButton(
                text=f"🎬 {movie['name']} ({movie['year']})",
                callback_data=f"{prefix}:{movie['code']}"
            )
        ])
    
    keyboard.append([InlineKeyboardButton(text="🔙 Asosiy menyu", callback_data="main_menu")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
