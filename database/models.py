from database.db import get_connection
from typing import Optional, List, Dict

class Movie:
    @staticmethod
    def add_movie(name: str, year: int, country: str, genre: str, actors: str, 
                  description: str, rating: float, code: str, video_file_id: str):
        """Yangi kino qo'shish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO movies (name, year, country, genre, actors, description, rating, code, video_file_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING id
        """, (name, year, country, genre, actors, description, rating, code, video_file_id))
        
        movie_id = cursor.fetchone()['id']
        conn.commit()
        cursor.close()
        conn.close()
        return movie_id
    
    @staticmethod
    def get_movie_by_code(code: str) -> Optional[Dict]:
        """Kod bo'yicha kinoni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM movies WHERE code = %s", (code,))
        movie = cursor.fetchone()
        
        cursor.close()
        conn.close()
        return movie
    
    @staticmethod
    def get_latest_movies(limit: int = 10) -> List[Dict]:
        """Eng yangi kinolarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM movies 
            ORDER BY created_at DESC 
            LIMIT %s
        """, (limit,))
        
        movies = cursor.fetchall()
        cursor.close()
        conn.close()
        return movies
    
    @staticmethod
    def get_top_rated_movies(limit: int = 10) -> List[Dict]:
        """Eng yuqori baholangan kinolarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM movies 
            WHERE rating_count > 0
            ORDER BY rating DESC, rating_count DESC 
            LIMIT %s
        """, (limit,))
        
        movies = cursor.fetchall()
        cursor.close()
        conn.close()
        return movies
    
    @staticmethod
    def get_movies_by_genre(genre: str, limit: int = 10) -> List[Dict]:
        """Janr bo'yicha kinolarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM movies 
            WHERE genre ILIKE %s
            ORDER BY rating DESC 
            LIMIT %s
        """, (f"%{genre}%", limit))
        
        movies = cursor.fetchall()
        cursor.close()
        conn.close()
        return movies
    
    @staticmethod
    def get_movies_by_country(country: str, limit: int = 10) -> List[Dict]:
        """Mamlakat bo'yicha kinolarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM movies 
            WHERE country ILIKE %s
            ORDER BY rating DESC 
            LIMIT %s
        """, (f"%{country}%", limit))
        
        movies = cursor.fetchall()
        cursor.close()
        conn.close()
        return movies
    
    @staticmethod
    def get_random_movie() -> Optional[Dict]:
        """Tasodifiy kino olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM movies ORDER BY RANDOM() LIMIT 1")
        movie = cursor.fetchone()
        
        cursor.close()
        conn.close()
        return movie
    
    @staticmethod
    def update_rating(code: str, new_rating: float):
        """Kino reytingini yangilash"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE movies 
            SET rating = %s, rating_count = rating_count + 1
            WHERE code = %s
        """, (new_rating, code))
        
        conn.commit()
        cursor.close()
        conn.close()
    
    @staticmethod
    def get_all_genres() -> List[str]:
        """Barcha janrlarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT DISTINCT genre FROM movies WHERE genre IS NOT NULL ORDER BY genre")
        genres = [row['genre'] for row in cursor.fetchall()]
        
        cursor.close()
        conn.close()
        return genres
    
    @staticmethod
    def get_all_countries() -> List[str]:
        """Barcha mamlakatlarni olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT DISTINCT country FROM movies WHERE country IS NOT NULL ORDER BY country")
        countries = [row['country'] for row in cursor.fetchall()]
        
        cursor.close()
        conn.close()
        return countries


class User:
    @staticmethod
    def get_or_create_user(user_id: int, username: str = None):
        """Foydalanuvchini olish yoki yaratish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
        user = cursor.fetchone()
        
        if not user:
            cursor.execute("""
                INSERT INTO users (user_id, username)
                VALUES (%s, %s)
                RETURNING *
            """, (user_id, username))
            user = cursor.fetchone()
            conn.commit()
        
        cursor.close()
        conn.close()
        return user
    
    @staticmethod
    def save_movie(user_id: int, movie_code: str):
        """Kinoni saqlangan ro'yxatga qo'shish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE users 
            SET saved_movies = array_append(saved_movies, %s)
            WHERE user_id = %s AND NOT (%s = ANY(saved_movies))
        """, (movie_code, user_id, movie_code))
        
        conn.commit()
        cursor.close()
        conn.close()
    
    @staticmethod
    def get_saved_movies(user_id: int) -> List[str]:
        """Saqlangan kinolar kodlarini olish"""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT saved_movies FROM users WHERE user_id = %s", (user_id,))
        result = cursor.fetchone()
        
        cursor.close()
        conn.close()
        return result['saved_movies'] if result and result['saved_movies'] else []
