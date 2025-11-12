def format_movie_card(movie: dict) -> str:
    """Kino kartasini formatlash - Dark Netflix uslubida"""
    rating = float(movie.get('rating', 0))
    rating_count = movie.get('rating_count', 0)
    
    if rating > 0:
        rating_stars = "⭐" * min(int(rating), 10)
        rating_display = f"{rating}/10 {rating_stars} ({rating_count} ta baho)"
    else:
        rating_display = "Hali baholanmagan"
    
    text = f"""
🎬 <b>{movie['name']}</b>

🗓 <b>Yili:</b> {movie['year']} | 🌍 <b>Davlat:</b> {movie['country']}
⭐ <b>Reyting:</b> {rating_display}
🎭 <b>Janr:</b> {movie['genre']}
👤 <b>Aktyorlar:</b> {movie['actors']}

🧩 <b>Tavsif:</b>
{movie['description']}

🔢 <b>Kino kodi:</b> <code>{movie['code']}</code>
"""
    return text.strip()


def format_review(review: dict) -> str:
    """Fikrni formatlash"""
    username = review.get('username', 'Anonim')
    text = review.get('text', '')
    rating = review.get('rating')
    date = review.get('date', '').strftime('%d.%m.%Y %H:%M') if review.get('date') else ''
    
    formatted = f"👤 <b>{username}</b>"
    if rating:
        formatted += f" • ⭐ {rating}/10"
    formatted += f"\n📅 {date}\n\n"
    if text:
        formatted += f"💬 {text}"
    
    return formatted


def format_reviews_list(reviews: list) -> str:
    """Fikrlar ro'yxatini formatlash"""
    if not reviews:
        return "❌ Hozircha bu kino uchun fikrlar yo'q."
    
    formatted = "💬 <b>Foydalanuvchilar fikrlari:</b>\n\n"
    formatted += "━━━━━━━━━━━━━━━━━━━━━\n\n"
    
    for review in reviews[:10]:  # Faqat 10 ta fikrni ko'rsatish
        formatted += format_review(review)
        formatted += "\n\n━━━━━━━━━━━━━━━━━━━━━\n\n"
    
    if len(reviews) > 10:
        formatted += f"... va yana {len(reviews) - 10} ta fikr"
    
    return formatted.strip()
