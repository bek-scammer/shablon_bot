import sqlite3

DB_PATH = "database/users.db"



def init_db():
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            name TEXT,
            age INTEGER,
            gender TEXT,
            photo TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS skips (
            from_user INTEGER,
            to_user INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS likes (
            from_user INTEGER,
            to_user INTEGER
        )
    """)

    db.commit()
    db.close()



def add_user(user_id: int, username: str, name: str, age: int, gender: str, photo: str):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute("""
        INSERT OR IGNORE INTO users (user_id, username, name, age, gender, photo)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, username, name, age, gender, photo))

    db.commit()
    db.close()


def add_skip(from_user: int, to_user: int):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute(
        "INSERT INTO skips (from_user, to_user) VALUES (?, ?)",
        (from_user, to_user)
    )

    db.commit()
    db.close()


def get_random_user(exclude_id: int):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute("""
        SELECT user_id, name, age, photo
        FROM users
        WHERE user_id != ?
        AND user_id NOT IN (
            SELECT to_user FROM skips WHERE from_user = ?
        )
        ORDER BY RANDOM()
        LIMIT 1
    """, (exclude_id, exclude_id))

    user = cur.fetchone()
    db.close()
    return user




def add_like(from_user: int, to_user: int):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute(
        "INSERT INTO likes (from_user, to_user) VALUES (?, ?)",
        (from_user, to_user)
    )

    db.commit()
    db.close()



def is_match(user1: int, user2: int) -> bool:
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute(
        "SELECT 1 FROM likes WHERE from_user = ? AND to_user = ?",
        (user2, user1)
    )

    result = cur.fetchone()
    db.close()
    return result is not None


def get_username(user_id: int):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute(
        "SELECT username FROM users WHERE user_id = ?",
        (user_id,)
    )

    row = cur.fetchone()
    db.close()
    return row[0] if row else None
