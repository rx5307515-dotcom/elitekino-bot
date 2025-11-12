import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    """PostgreSQL ulanishini qaytaradi"""
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

def init_db():
    """Database jadvallarini yaratadi"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Movies jadvali
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            year INTEGER,
            country VARCHAR(100),
            genre VARCHAR(100),
            actors TEXT,
            description TEXT,
            rating DECIMAL(3, 1) DEFAULT 0,
            rating_count INTEGER DEFAULT 0,
            code VARCHAR(4) UNIQUE NOT NULL,
            video_file_id VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Reviews jadvali
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id SERIAL PRIMARY KEY,
            movie_code VARCHAR(4) NOT NULL,
            user_id BIGINT NOT NULL,
            username VARCHAR(100),
            text TEXT,
            rating INTEGER CHECK (rating >= 1 AND rating <= 10),
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (movie_code) REFERENCES movies(code) ON DELETE CASCADE
        )
    """)
    
    # Users jadvali
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            user_id BIGINT UNIQUE NOT NULL,
            username VARCHAR(100),
            saved_movies TEXT[] DEFAULT '{}',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Database jadvallar muvaffaqiyatli yaratildi!")

if __name__ == "__main__":
    init_db()
