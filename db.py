import sqlite3

def init_db():
    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE,
            title TEXT,
            file_id TEXT,
            duration TEXT,
            genre TEXT,
            views INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def add_movie(code, title, file_id, duration, genre):
    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO movies (code, title, file_id, duration, genre, views)
        VALUES (?, ?, ?, ?, ?, COALESCE((SELECT views FROM movies WHERE code=?), 0))
    """, (code, title, file_id, duration, genre, code))
    conn.commit()
    conn.close()

def get_movie(code):
    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()
    cur.execute("SELECT title, file_id, duration, genre, views FROM movies WHERE code=?", (code,))
    movie = cur.fetchone()
    conn.close()
    return movie

def increment_views(code):
    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()
    cur.execute("UPDATE movies SET views = views + 1 WHERE code=?", (code,))
    conn.commit()
    conn.close()
