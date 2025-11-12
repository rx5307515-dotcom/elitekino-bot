from database.db import get_connection
from database.models import Movie
from typing import List, Dict

class ReviewManager:
    @staticmethod
    def add_review(movie_code: str, user_id: int, username: str, text: str = None, rating: int = None):
        """Fikr yoki baho qo'shish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO reviews (movie_code, user_id, username, text, rating)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id
        """, (movie_code, user_id, username, text, rating))
        
        review_id = cursor.fetchone()['id']
        conn.commit()
        
        # Agar baho berilgan bo'lsa, o'rtacha reytingni yangilash
        if rating:
            ReviewManager._update_average_rating(movie_code)
        
        cursor.close()
        conn.close()
        return review_id
    
    @staticmethod
    def get_reviews_by_movie(movie_code: str) -> List[Dict]:
        """Kino uchun barcha fikrlarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM reviews 
            WHERE movie_code = %s AND text IS NOT NULL
            ORDER BY date DESC
        """, (movie_code,))
        
        reviews = cursor.fetchall()
        cursor.close()
        conn.close()
        return reviews
    
    @staticmethod
    def get_user_rating(movie_code: str, user_id: int):
        """Foydalanuvchi berilgan baholni tekshirish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT rating FROM reviews 
            WHERE movie_code = %s AND user_id = %s AND rating IS NOT NULL
            ORDER BY date DESC LIMIT 1
        """, (movie_code, user_id))
        
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result['rating'] if result else None
    
    @staticmethod
    def _update_average_rating(movie_code: str):
        """O'rtacha reytingni yangilash"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT AVG(rating)::DECIMAL(3,1) as avg_rating, COUNT(*) as count
            FROM reviews 
            WHERE movie_code = %s AND rating IS NOT NULL
        """, (movie_code,))
        
        result = cursor.fetchone()
        avg_rating = float(result['avg_rating']) if result['avg_rating'] else 0
        count = result['count'] if result else 0
        
        cursor.execute("""
            UPDATE movies 
            SET rating = %s, rating_count = %s
            WHERE code = %s
        """, (avg_rating, count, movie_code))
        
        conn.commit()
        cursor.close()
        conn.close()
